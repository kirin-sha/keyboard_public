/*
 * Copyright (c) 2026 Kirin-sha
 *
 * SPDX-License-Identifier: MIT
 *
 * 二重マトリクス（duplex matrix / ジャパニーズ・デュプレックス）用の kscan ドライバ。
 *
 *   前半（行 0 .. R-1）  : ROW を 1 本ずつ Low にして COL を読む（COL2ROW 側）
 *   後半（行 R .. 2R-1） : COL を 1 本ずつ Low にして ROW を読む（ROW2COL 側）
 *
 * ROW と COL の両方が出力にも入力にもなるため、ZMK 標準の zmk,kscan-gpio-matrix
 * を 2 つ並べる方法では動かない（ピンの設定が衝突する）。このドライバは常時ポーリングで
 * 両方向を読み、Deep Sleep に入るときだけ「ROW を Low・COL を入力（SENSE）」にして
 * COL2ROW 側のキーで復帰できるようにする。
 *
 * GPIO フラグは (GPIO_ACTIVE_LOW | GPIO_PULL_UP) を指定すること。
 * 論理値 1 = 物理 Low = 押下 として扱う。
 */

#include <zephyr/device.h>
#include <zephyr/devicetree.h>
#include <zephyr/drivers/gpio.h>
#include <zephyr/drivers/kscan.h>
#include <zephyr/kernel.h>
#include <zephyr/logging/log.h>
#include <zephyr/pm/device.h>
#include <zephyr/sys/util.h>

#include <zmk/debounce.h>

LOG_MODULE_REGISTER(kscan_duplex_matrix, CONFIG_KSCAN_LOG_LEVEL);

#define DT_DRV_COMPAT zmk_kscan_gpio_duplex_matrix

struct kscan_duplex_config {
    const struct gpio_dt_spec *rows;
    const struct gpio_dt_spec *cols;
    size_t nrows; /* 物理 ROW 本数（論理行数はこの 2 倍） */
    size_t ncols;
    struct zmk_debounce_config debounce_config;
    int32_t debounce_scan_period_ms;
    int32_t poll_period_ms;
    int32_t idle_poll_period_ms;
    int32_t idle_after_ms;
    uint32_t settle_us;
};

struct kscan_duplex_data {
    const struct device *dev;
    kscan_callback_t callback;
    struct k_work_delayable work;
    int64_t scan_time;
    int64_t last_active_time; /* 最後にキーが押されていた（または判定中だった）時刻 */
    bool enabled;
    /* 論理 (2 * nrows) x ncols。index = row * ncols + col */
    struct zmk_debounce_state *state;
};

/* 入力（プルアップ）に戻す。dt のフラグ（PULL_UP / ACTIVE_LOW）がそのまま使われる。 */
static int pin_input(const struct gpio_dt_spec *spec) {
    return gpio_pin_configure_dt(spec, GPIO_INPUT);
}

/* 出力して Low（論理 active）にする。出力時はプル設定を外す。 */
static int pin_drive_active(const struct gpio_dt_spec *spec) {
    return gpio_pin_configure(spec->port, spec->pin,
                              GPIO_OUTPUT_ACTIVE | (spec->dt_flags & GPIO_ACTIVE_LOW));
}

/* Low にしていた線を入力（プルアップ）に戻す。 */
static int pin_release(const struct device *dev, const struct gpio_dt_spec *spec) {
    ARG_UNUSED(dev);
    return pin_input(spec);
}

static int setup_all_inputs(const struct device *dev) {
    const struct kscan_duplex_config *config = dev->config;

    for (size_t i = 0; i < config->nrows; i++) {
        int err = gpio_pin_interrupt_configure_dt(&config->rows[i], GPIO_INT_DISABLE);
        err = err ? err : pin_input(&config->rows[i]);
        if (err) {
            LOG_ERR("row %d の設定に失敗: %d", (int)i, err);
            return err;
        }
    }
    for (size_t i = 0; i < config->ncols; i++) {
        int err = gpio_pin_interrupt_configure_dt(&config->cols[i], GPIO_INT_DISABLE);
        err = err ? err : pin_input(&config->cols[i]);
        if (err) {
            LOG_ERR("col %d の設定に失敗: %d", (int)i, err);
            return err;
        }
    }
    return 0;
}

/* 片方向ぶんの走査。outputs を 1 本ずつ Low にして inputs を読む。 */
static int scan_half(const struct device *dev, const struct gpio_dt_spec *outputs, size_t nout,
                     const struct gpio_dt_spec *inputs, size_t nin, bool outputs_are_rows) {
    const struct kscan_duplex_config *config = dev->config;
    struct kscan_duplex_data *data = dev->data;

    for (size_t o = 0; o < nout; o++) {
        int err = pin_drive_active(&outputs[o]);
        if (err) {
            LOG_ERR("出力 %d を Low にできません: %d", (int)o, err);
            return err;
        }
        if (config->settle_us > 0) {
            k_busy_wait(config->settle_us);
        }

        for (size_t i = 0; i < nin; i++) {
            int active = gpio_pin_get_dt(&inputs[i]);
            if (active < 0) {
                pin_release(dev, &outputs[o]);
                return active;
            }

            /* COL2ROW 側: 行 = 出力した ROW、列 = 読んだ COL
             * ROW2COL 側: 行 = 読んだ ROW + nrows、列 = 出力した COL */
            size_t row = outputs_are_rows ? o : i + config->nrows;
            size_t col = outputs_are_rows ? i : o;

            zmk_debounce_update(&data->state[row * config->ncols + col], active,
                                config->debounce_scan_period_ms, &config->debounce_config);
        }

        err = pin_release(dev, &outputs[o]);
        if (err) {
            return err;
        }
    }
    return 0;
}

static void kscan_duplex_read(const struct device *dev) {
    const struct kscan_duplex_config *config = dev->config;
    struct kscan_duplex_data *data = dev->data;

    if (!data->enabled) {
        return;
    }

    int err = scan_half(dev, config->rows, config->nrows, config->cols, config->ncols, true);
    if (!err) {
        err = scan_half(dev, config->cols, config->ncols, config->rows, config->nrows, false);
    }
    if (err) {
        LOG_ERR("走査に失敗: %d", err);
    }

    bool keep_fast = false;
    for (size_t r = 0; r < config->nrows * 2; r++) {
        for (size_t c = 0; c < config->ncols; c++) {
            struct zmk_debounce_state *st = &data->state[r * config->ncols + c];

            if (zmk_debounce_get_changed(st) && data->callback) {
                data->callback(dev, r, c, zmk_debounce_is_pressed(st));
            }
            keep_fast = keep_fast || zmk_debounce_is_active(st);
        }
    }

    /*
     * 走査間隔
     *   キーを押している／判定中           : debounce-scan-period-ms（1ms）
     *   離してから idle-after-ms（200ms）まで : poll-period-ms（10ms）
     *   それ以降                           : idle-poll-period-ms（50ms）
     * BLE Micro Pro 用 QMK の「200ms 後に 17ms → 51ms へ間引く」と同じ考え方。
     */
    int64_t now = k_uptime_get();
    int32_t interval;

    if (keep_fast) {
        data->last_active_time = now;
        interval = config->debounce_scan_period_ms;
    } else if (now - data->last_active_time < config->idle_after_ms) {
        interval = config->poll_period_ms;
    } else {
        interval = config->idle_poll_period_ms;
    }
    data->scan_time += interval;

    /* 処理が遅れて予定時刻を過ぎていたら、今から数え直す */
    if (data->scan_time < now) {
        data->scan_time = now;
    }

    k_work_reschedule(&data->work, K_TIMEOUT_ABS_MS(data->scan_time));
}

static void kscan_duplex_work_handler(struct k_work *work) {
    struct k_work_delayable *dwork = k_work_delayable_from_work(work);
    struct kscan_duplex_data *data = CONTAINER_OF(dwork, struct kscan_duplex_data, work);

    kscan_duplex_read(data->dev);
}

static int kscan_duplex_configure(const struct device *dev, const kscan_callback_t callback) {
    struct kscan_duplex_data *data = dev->data;

    if (!callback) {
        return -EINVAL;
    }
    data->callback = callback;
    return 0;
}

static int kscan_duplex_enable(const struct device *dev) {
    struct kscan_duplex_data *data = dev->data;

    data->enabled = true;
    data->scan_time = k_uptime_get();
    data->last_active_time = data->scan_time;
    k_work_reschedule(&data->work, K_NO_WAIT);
    return 0;
}

static int kscan_duplex_disable(const struct device *dev) {
    struct kscan_duplex_data *data = dev->data;

    data->enabled = false;
    k_work_cancel_delayable(&data->work);
    return 0;
}

#if IS_ENABLED(CONFIG_PM_DEVICE)

/*
 * Deep Sleep（System OFF）用の待ち受け状態にする。
 * ROW をすべて Low にし、COL を入力＋レベル割り込み（nRF では SENSE）にする。
 * これで COL2ROW 側（行 0〜5）のキーを押すと復帰する。
 * ROW2COL 側のキーは同時に待ち受けられないため、復帰には使えない。
 */
static int setup_wakeup(const struct device *dev) {
    const struct kscan_duplex_config *config = dev->config;

    for (size_t i = 0; i < config->ncols; i++) {
        int err = pin_input(&config->cols[i]);
        err = err ? err : gpio_pin_interrupt_configure_dt(&config->cols[i], GPIO_INT_LEVEL_ACTIVE);
        if (err) {
            LOG_ERR("復帰用の col %d を設定できません: %d", (int)i, err);
            return err;
        }
    }
    for (size_t i = 0; i < config->nrows; i++) {
        int err = pin_drive_active(&config->rows[i]);
        if (err) {
            return err;
        }
    }
    return 0;
}

static int kscan_duplex_pm_action(const struct device *dev, enum pm_device_action action) {
    switch (action) {
    case PM_DEVICE_ACTION_SUSPEND:
        kscan_duplex_disable(dev);
        return setup_wakeup(dev);
    case PM_DEVICE_ACTION_RESUME: {
        int err = setup_all_inputs(dev);
        if (err) {
            return err;
        }
        return kscan_duplex_enable(dev);
    }
    default:
        return -ENOTSUP;
    }
}

#endif /* IS_ENABLED(CONFIG_PM_DEVICE) */

static int kscan_duplex_init(const struct device *dev) {
    const struct kscan_duplex_config *config = dev->config;
    struct kscan_duplex_data *data = dev->data;

    data->dev = dev;
    k_work_init_delayable(&data->work, kscan_duplex_work_handler);

    for (size_t i = 0; i < config->nrows; i++) {
        if (!gpio_is_ready_dt(&config->rows[i])) {
            return -ENODEV;
        }
    }
    for (size_t i = 0; i < config->ncols; i++) {
        if (!gpio_is_ready_dt(&config->cols[i])) {
            return -ENODEV;
        }
    }

#if IS_ENABLED(CONFIG_PM_DEVICE)
    /* ZMK が RESUME してから走査を始める（ZMK 標準の matrix ドライバと同じ流れ） */
    pm_device_init_suspended(dev);
    return 0;
#else
    return setup_all_inputs(dev);
#endif
}

static const struct kscan_driver_api kscan_duplex_api = {
    .config = kscan_duplex_configure,
    .enable_callback = kscan_duplex_enable,
    .disable_callback = kscan_duplex_disable,
};

#define KSCAN_DUPLEX_INIT(n)                                                                       \
    BUILD_ASSERT(DT_INST_PROP(n, debounce_press_ms) <= DEBOUNCE_COUNTER_MAX,                       \
                 "debounce-press-ms is too large");                                                \
    BUILD_ASSERT(DT_INST_PROP(n, debounce_release_ms) <= DEBOUNCE_COUNTER_MAX,                     \
                 "debounce-release-ms is too large");                                              \
                                                                                                   \
    static const struct gpio_dt_spec kscan_duplex_rows_##n[] = {                                   \
        DT_INST_FOREACH_PROP_ELEM_SEP(n, row_gpios, GPIO_DT_SPEC_GET_BY_IDX, (, ))};               \
    static const struct gpio_dt_spec kscan_duplex_cols_##n[] = {                                   \
        DT_INST_FOREACH_PROP_ELEM_SEP(n, col_gpios, GPIO_DT_SPEC_GET_BY_IDX, (, ))};               \
                                                                                                   \
    static struct zmk_debounce_state                                                               \
        kscan_duplex_state_##n[2 * DT_INST_PROP_LEN(n, row_gpios) *                                \
                               DT_INST_PROP_LEN(n, col_gpios)];                                    \
                                                                                                   \
    static struct kscan_duplex_data kscan_duplex_data_##n = {                                      \
        .state = kscan_duplex_state_##n,                                                           \
    };                                                                                             \
                                                                                                   \
    static const struct kscan_duplex_config kscan_duplex_config_##n = {                            \
        .rows = kscan_duplex_rows_##n,                                                             \
        .cols = kscan_duplex_cols_##n,                                                             \
        .nrows = ARRAY_SIZE(kscan_duplex_rows_##n),                                                \
        .ncols = ARRAY_SIZE(kscan_duplex_cols_##n),                                                \
        .debounce_config =                                                                         \
            {                                                                                      \
                .debounce_press_ms = DT_INST_PROP(n, debounce_press_ms),                           \
                .debounce_release_ms = DT_INST_PROP(n, debounce_release_ms),                       \
            },                                                                                     \
        .debounce_scan_period_ms = DT_INST_PROP(n, debounce_scan_period_ms),                       \
        .poll_period_ms = DT_INST_PROP(n, poll_period_ms),                                         \
        .idle_poll_period_ms = DT_INST_PROP(n, idle_poll_period_ms),                               \
        .idle_after_ms = DT_INST_PROP(n, idle_after_ms),                                           \
        .settle_us = DT_INST_PROP(n, settle_time_us),                                              \
    };                                                                                             \
                                                                                                   \
    PM_DEVICE_DT_INST_DEFINE(n, kscan_duplex_pm_action);                                           \
                                                                                                   \
    DEVICE_DT_INST_DEFINE(n, &kscan_duplex_init, PM_DEVICE_DT_INST_GET(n),                         \
                          &kscan_duplex_data_##n, &kscan_duplex_config_##n, POST_KERNEL,           \
                          CONFIG_KSCAN_INIT_PRIORITY, &kscan_duplex_api);

DT_INST_FOREACH_STATUS_OKAY(KSCAN_DUPLEX_INIT)
