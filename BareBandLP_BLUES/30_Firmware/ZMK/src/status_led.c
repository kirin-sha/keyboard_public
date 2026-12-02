/*
 * Copyright (c) 2026 Kirin-sha
 * SPDX-License-Identifier: MIT
 *
 * BareBandLP のインジケーター LED を、BMP（BLE Micro Pro）のファームウェアと同じ光り方にする。
 *
 *   起動直後        : 電池残量を点滅回数で表示（3 回 = 70% より多い、2 回 = 30% より多い、1 回 = それ以下）
 *   接続待ちのあいだ : 5 秒ごとに短く 2 回点滅
 *   接続したとき    : 0.3 秒だけ点灯
 *   接続中          : 消灯
 *   スリープ        : 消灯
 */

#include <zephyr/kernel.h>
#include <zephyr/device.h>
#include <zephyr/drivers/gpio.h>
#include <zephyr/init.h>
#include <zephyr/logging/log.h>

#include <zmk/event_manager.h>
#include <zmk/events/activity_state_changed.h>
#include <zmk/events/ble_active_profile_changed.h>
#include <zmk/ble.h>

#if IS_ENABLED(CONFIG_ZMK_BATTERY_REPORTING)
#include <zmk/battery.h>
#include <zmk/events/battery_state_changed.h>
#endif

LOG_MODULE_REGISTER(barebandlp_status_led, CONFIG_ZMK_LOG_LEVEL);

static const struct gpio_dt_spec led = GPIO_DT_SPEC_GET(DT_NODELABEL(indicator_led), gpios);

struct step {
    uint8_t on;
    uint16_t ms;
};

enum pattern { PAT_NONE, PAT_BATTERY, PAT_CONNECTED, PAT_ADVERTISING };

/* BMP の bmp_indicator_led.c と同じタイミング */
static const struct step adv_steps[] = {{1, 50}, {0, 100}, {1, 50}, {0, 4800}};
static const struct step conn_steps[] = {{1, 300}, {0, 2700}};
static struct step batt_steps[6];
static uint8_t batt_len;

static enum pattern current = PAT_NONE;
static uint8_t step_index;
static bool initialized;
static bool sleeping;
static bool battery_pending;
static bool battery_shown;
static bool connected_pending;
static bool was_connected;
static int last_profile = -1;

static struct k_work_delayable step_work;

static void led_set(bool on) { gpio_pin_set_dt(&led, on ? 1 : 0); }

static void choose_next(void) {
    step_index = 0;
    if (sleeping) {
        current = PAT_NONE;
    } else if (battery_pending) {
        battery_pending = false;
        current = PAT_BATTERY;
    } else if (connected_pending) {
        connected_pending = false;
        current = PAT_CONNECTED;
    } else if (!zmk_ble_active_profile_is_connected()) {
        current = PAT_ADVERTISING;
    } else {
        current = PAT_NONE;
    }
}

static void step_handler(struct k_work *work) {
    for (int guard = 0; guard < 4; guard++) {
        if (current == PAT_NONE) {
            choose_next();
            if (current == PAT_NONE) {
                led_set(false);
                return;
            }
        }

        const struct step *steps;
        size_t len;
        switch (current) {
        case PAT_BATTERY:
            steps = batt_steps;
            len = batt_len;
            break;
        case PAT_CONNECTED:
            steps = conn_steps;
            len = ARRAY_SIZE(conn_steps);
            break;
        default:
            steps = adv_steps;
            len = ARRAY_SIZE(adv_steps);
            break;
        }

        if (step_index < len) {
            led_set(steps[step_index].on);
            k_work_schedule(&step_work, K_MSEC(steps[step_index].ms));
            step_index++;
            return;
        }

        /* パターンが一周したら、次に何を出すか選び直す（接続待ちならもう一周） */
        current = PAT_NONE;
    }
}

/* 接続待ちの点滅や消灯中なら、いま出すべきものにすぐ切り替える */
static void kick(void) {
    if (!initialized) {
        return;
    }
    if (current == PAT_NONE || current == PAT_ADVERTISING) {
        current = PAT_NONE;
        k_work_reschedule(&step_work, K_NO_WAIT);
    }
}

#if IS_ENABLED(CONFIG_ZMK_BATTERY_REPORTING)
static void queue_battery(uint8_t percent) {
    if (battery_shown) {
        return;
    }
    battery_shown = true;

    uint8_t blinks = percent > 70 ? 3 : (percent > 30 ? 2 : 1);
    batt_len = 0;
    for (uint8_t i = 0; i < blinks; i++) {
        batt_steps[batt_len++] = (struct step){1, 100};
        batt_steps[batt_len++] = (struct step){0, 200};
    }
    /* 合計 3 秒で次の表示へ（BMP と同じ） */
    batt_steps[batt_len - 1].ms = 3000 - (blinks * 300 - 200);

    battery_pending = true;
    kick();
}
#endif

static int status_led_listener(const zmk_event_t *eh) {
    const struct zmk_activity_state_changed *act = as_zmk_activity_state_changed(eh);
    if (act) {
        if (act->state == ZMK_ACTIVITY_SLEEP) {
            sleeping = true;
            if (initialized) {
                k_work_cancel_delayable(&step_work);
                current = PAT_NONE;
                led_set(false);
            }
        }
        return ZMK_EV_EVENT_BUBBLE;
    }

#if IS_ENABLED(CONFIG_ZMK_BATTERY_REPORTING)
    const struct zmk_battery_state_changed *batt = as_zmk_battery_state_changed(eh);
    if (batt) {
        queue_battery(batt->state_of_charge);
        return ZMK_EV_EVENT_BUBBLE;
    }
#endif

    if (as_zmk_ble_active_profile_changed(eh)) {
        const bool connected = zmk_ble_active_profile_is_connected();
        const int profile = zmk_ble_active_profile_index();

        if (connected && (!was_connected || profile != last_profile)) {
            connected_pending = true;
        }
        was_connected = connected;
        last_profile = profile;
        kick();
    }

    return ZMK_EV_EVENT_BUBBLE;
}

ZMK_LISTENER(barebandlp_status_led, status_led_listener);
ZMK_SUBSCRIPTION(barebandlp_status_led, zmk_activity_state_changed);
ZMK_SUBSCRIPTION(barebandlp_status_led, zmk_ble_active_profile_changed);
#if IS_ENABLED(CONFIG_ZMK_BATTERY_REPORTING)
ZMK_SUBSCRIPTION(barebandlp_status_led, zmk_battery_state_changed);
#endif

static int status_led_init(void) {
    if (!gpio_is_ready_dt(&led)) {
        LOG_ERR("indicator LED GPIO is not ready");
        return -ENODEV;
    }
    gpio_pin_configure_dt(&led, GPIO_OUTPUT_INACTIVE);
    k_work_init_delayable(&step_work, step_handler);
    initialized = true;

#if IS_ENABLED(CONFIG_ZMK_BATTERY_REPORTING)
    /* 電池残量の測定がこれより先に終わっていた場合 */
    uint8_t soc = zmk_battery_state_of_charge();
    if (soc > 0) {
        queue_battery(soc);
    }
#endif

    kick();
    return 0;
}

SYS_INIT(status_led_init, APPLICATION, CONFIG_APPLICATION_INIT_PRIORITY);
