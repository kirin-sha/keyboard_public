/*
 * Copyright (c) 2026 Kirin-sha
 * SPDX-License-Identifier: MIT
 *
 * ZMK Dynamic Keymapper（ZDKM）のロックを自動で解除する。
 *
 * ZDKM は、ブラウザーから書き込む前にキーボード上の &zdkm_unlock キーを押させる。
 * BareBandLP では Vial・ZMK Studio と同じくロック解除の操作を不要にしているので、
 * USB につながっているあいだ、ブラウザーが解除を求めたら（ARMSESSION）すぐに解除する。
 * 解除は ZDKM の専用ポートを開いているあいだだけ有効で、ポートを閉じると元に戻る（ZDKM の仕様）。
 * USB が外れているあいだは何もしない（電池の消費を増やさないため）。
 */

#include <zephyr/kernel.h>
#include <zephyr/init.h>

#include <zmk/event_manager.h>
#include <zmk/usb.h>
#include <zmk/events/usb_conn_state_changed.h>

/* ZDKM の src/runtime.h で公開されている関数（ブラウザーが解除を求めていて、ポートが開いているときだけ解除する） */
void zdkm_authorize(void);

#define POLL_MS 200

static void poll_work_handler(struct k_work *work);
static K_WORK_DELAYABLE_DEFINE(poll_work, poll_work_handler);

static void poll_work_handler(struct k_work *work) {
    ARG_UNUSED(work);
    if (zmk_usb_get_conn_state() == ZMK_USB_CONN_NONE) {
        return;
    }
    zdkm_authorize();
    k_work_reschedule(&poll_work, K_MSEC(POLL_MS));
}

static int usb_listener(const zmk_event_t *eh) {
    ARG_UNUSED(eh);
    if (zmk_usb_get_conn_state() != ZMK_USB_CONN_NONE) {
        k_work_reschedule(&poll_work, K_MSEC(POLL_MS));
    } else {
        k_work_cancel_delayable(&poll_work);
    }
    return ZMK_EV_EVENT_BUBBLE;
}

ZMK_LISTENER(barebandlp_zdkm_auto_unlock, usb_listener);
ZMK_SUBSCRIPTION(barebandlp_zdkm_auto_unlock, zmk_usb_conn_state_changed);

static int auto_unlock_init(void) {
    if (zmk_usb_get_conn_state() != ZMK_USB_CONN_NONE) {
        k_work_reschedule(&poll_work, K_MSEC(POLL_MS));
    }
    return 0;
}

SYS_INIT(auto_unlock_init, APPLICATION, CONFIG_APPLICATION_INIT_PRIORITY);
