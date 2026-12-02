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
