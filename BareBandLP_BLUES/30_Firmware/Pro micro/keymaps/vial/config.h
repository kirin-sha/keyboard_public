// Copyright 2026 Kirin-sha
// SPDX-License-Identifier: GPL-2.0-or-later

#pragma once

// keyboard.json の vial.keyboard_uid と同じ値（layout.vil をそのまま読み込めるよう有線版で共通）
#ifndef VIAL_KEYBOARD_UID
#    define VIAL_KEYBOARD_UID {0xFB, 0x27, 0x5E, 0xED, 0x13, 0xC5, 0x72, 0x00}
#endif

// Vial のロック解除（セキュリティモード）: Esc と Enter を同時に押す
// rules.mk で VIAL_INSECURE = yes にしているので、今は使われない。セキュリティモードに戻すときのために残している
#define VIAL_UNLOCK_COMBO_ROWS { 0, 9 }
#define VIAL_UNLOCK_COMBO_COLS { 0, 6 }

// EEPROM（1KB）に収めるための登録数。キーオーバーライドは日本語配列で使うことが多いので 8 のまま残す
#define VIAL_TAP_DANCE_ENTRIES 4
#define VIAL_COMBO_ENTRIES 4
#define VIAL_KEY_OVERRIDE_ENTRIES 8
#define VIAL_ALT_REPEAT_KEY_ENTRIES 4

// 容量削減（QMK の「Squeezing the most out of AVR」の内容）。MX Locking スイッチ、ワンショットキーは使わない
// レイヤーは 3 枚なので 8 枚までに制限する
#undef LOCKING_SUPPORT_ENABLE
#undef LOCKING_RESYNC_ENABLE
#define NO_ACTION_ONESHOT
#define LAYER_STATE_8BIT
