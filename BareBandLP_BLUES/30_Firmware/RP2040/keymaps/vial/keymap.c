// Copyright 2026 Kirin-sha
// SPDX-License-Identifier: GPL-2.0-or-later

#include QMK_KEYBOARD_H

// 初期キーマップ（BareBandLP_Layout.vil と同じ内容）
//   A段左端: 押すと半角／全角、長押しで左 Ctrl
//   レイヤー 1（スペースの長押し）: Esc = ブートローダー、Enter = アンダーグローのオン／オフ、
//   矢印 左／右 = 光り方の切り替え、4 方向スイッチ 上下左右 = 色相・彩度、エンコーダ = 明るさ
// 中央ボタンは空欄（KC_NO）。RKJXT1F42001 は倒したときに中央ボタンも反応するため。
// ANO エンコーダで中央ボタンを使う場合は Vial で割り当ててください。

const uint16_t PROGMEM keymaps[][MATRIX_ROWS][MATRIX_COLS] = {
    [0] = LAYOUT(
        KC_MUTE, KC_VOLD, KC_VOLU,                                             // 上段左
        KC_MUTE, KC_VOLD, KC_VOLU,                                             // 上段右
        KC_ESC, KC_1,                                                          // Esc / 1
        KC_EQL, KC_INT3, KC_DEL,                                               // 数字段右端
        KC_TAB,                                                                // Tab
        KC_LBRC, KC_BSPC,                                                      // Q段右端
        LCTL_T(KC_GRV),                                                       // A段左端
        KC_QUOT, KC_ENT,                                                       // A段右端
        MS_UP,                                                                 // 4 方向スイッチ上
        KC_LSFT,                                                               // Shift
        KC_INT1, KC_RSFT,                                                      // Z段右端
        MS_LEFT, KC_NO, MS_RGHT,                                               // 4 方向スイッチ左・中央ボタン・右
        KC_LCTL,                                                               // 左Ctrl
        RCTL_T(KC_UP),                                                         // 矢印上
        MS_DOWN,                                                               // 4 方向スイッチ下
        KC_LEFT, KC_DOWN, RCTL_T(KC_RIGHT),                                    // 矢印左・下・右
        KC_Z, KC_X, KC_C, KC_V, KC_B,                                          // Z〜B
        KC_LGUI,                                                               // Win
        KC_A, KC_S, KC_D, KC_F, KC_G,                                          // A〜G
        KC_Q, KC_W, KC_E, KC_R, KC_T,                                          // Q〜T
        KC_2, KC_3, KC_4, KC_5, KC_6,                                          // 2〜6
        KC_LALT, KC_INT5, LT(1, KC_SPC),                                       // 親指左
        LT(1, KC_SPC), KC_INT4, KC_RALT,                                       // 親指右
        KC_7, KC_8, KC_9, KC_0, KC_MINS,                                       // 7〜-
        KC_Y, KC_U, KC_I, KC_O, KC_P,                                          // Y〜P
        KC_H, KC_J, KC_K, KC_L, KC_SCLN,                                       // H〜;
        KC_N, KC_M, KC_COMM, KC_DOT, KC_SLSH                                   // N〜/
    ),
    [1] = LAYOUT(
        KC_TRNS, KC_TRNS, KC_TRNS,                                             // 上段左
        KC_TRNS, KC_TRNS, KC_TRNS,                                             // 上段右
        QK_BOOT, KC_TRNS,                                                      // Esc / 1
        KC_TRNS, KC_TRNS, KC_TRNS,                                             // 数字段右端
        KC_TRNS,                                                               // Tab
        KC_RBRC, KC_TRNS,                                                      // Q段右端
        KC_TRNS,                                                               // A段左端
        KC_NUHS, UG_TOGG,                                                      // A段右端
        UG_HUEU,                                                               // 4 方向スイッチ上
        KC_TRNS,                                                               // Shift
        KC_TRNS, KC_TRNS,                                                      // Z段右端
        UG_SATD, KC_TRNS, UG_SATU,                                             // 4 方向スイッチ左・中央ボタン・右
        KC_TRNS,                                                               // 左Ctrl
        KC_TRNS,                                                               // 矢印上
        UG_HUED,                                                               // 4 方向スイッチ下
        UG_PREV, KC_TRNS, UG_NEXT,                                             // 矢印左・下・右
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                           // Z〜B
        KC_TRNS,                                                               // Win
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                           // A〜G
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                           // Q〜T
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                           // 2〜6
        KC_TRNS, KC_TRNS, KC_TRNS,                                             // 親指左
        KC_TRNS, KC_TRNS, KC_TRNS,                                             // 親指右
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                           // 7〜-
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                           // Y〜P
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                           // H〜;
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS                            // N〜/
    ),
    [2] = LAYOUT(
        KC_TRNS, KC_TRNS, KC_TRNS,                                             // 上段左
        KC_TRNS, KC_TRNS, KC_TRNS,                                             // 上段右
        KC_TRNS, KC_TRNS,                                                      // Esc / 1
        KC_TRNS, KC_TRNS, KC_TRNS,                                             // 数字段右端
        KC_TRNS,                                                               // Tab
        KC_TRNS, KC_TRNS,                                                      // Q段右端
        KC_TRNS,                                                               // A段左端
        KC_TRNS, KC_TRNS,                                                      // A段右端
        KC_TRNS,                                                               // 4 方向スイッチ上
        KC_TRNS,                                                               // Shift
        KC_TRNS, KC_TRNS,                                                      // Z段右端
        KC_TRNS, KC_TRNS, KC_TRNS,                                             // 4 方向スイッチ左・中央ボタン・右
        KC_TRNS,                                                               // 左Ctrl
        KC_TRNS,                                                               // 矢印上
        KC_TRNS,                                                               // 4 方向スイッチ下
        KC_TRNS, KC_TRNS, KC_TRNS,                                             // 矢印左・下・右
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                           // Z〜B
        KC_TRNS,                                                               // Win
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                           // A〜G
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                           // Q〜T
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                           // 2〜6
        KC_TRNS, KC_TRNS, KC_TRNS,                                             // 親指左
        KC_TRNS, KC_TRNS, KC_TRNS,                                             // 親指右
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                           // 7〜-
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                           // Y〜P
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                           // H〜;
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS                            // N〜/
    ),
    [3] = LAYOUT(
        KC_TRNS, KC_TRNS, KC_TRNS,                                             // 上段左
        KC_TRNS, KC_TRNS, KC_TRNS,                                             // 上段右
        KC_TRNS, KC_TRNS,                                                      // Esc / 1
        KC_TRNS, KC_TRNS, KC_TRNS,                                             // 数字段右端
        KC_TRNS,                                                               // Tab
        KC_TRNS, KC_TRNS,                                                      // Q段右端
        KC_TRNS,                                                               // A段左端
        KC_TRNS, KC_TRNS,                                                      // A段右端
        KC_TRNS,                                                               // 4 方向スイッチ上
        KC_TRNS,                                                               // Shift
        KC_TRNS, KC_TRNS,                                                      // Z段右端
        KC_TRNS, KC_TRNS, KC_TRNS,                                             // 4 方向スイッチ左・中央ボタン・右
        KC_TRNS,                                                               // 左Ctrl
        KC_TRNS,                                                               // 矢印上
        KC_TRNS,                                                               // 4 方向スイッチ下
        KC_TRNS, KC_TRNS, KC_TRNS,                                             // 矢印左・下・右
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                           // Z〜B
        KC_TRNS,                                                               // Win
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                           // A〜G
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                           // Q〜T
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                           // 2〜6
        KC_TRNS, KC_TRNS, KC_TRNS,                                             // 親指左
        KC_TRNS, KC_TRNS, KC_TRNS,                                             // 親指右
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                           // 7〜-
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                           // Y〜P
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS,                           // H〜;
        KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS, KC_TRNS                            // N〜/
    ),
};

#if defined(ENCODER_MAP_ENABLE)
const uint16_t PROGMEM encoder_map[][NUM_ENCODERS][NUM_DIRECTIONS] = {
    [0] = { ENCODER_CCW_CW(MS_WHLD, MS_WHLU) },
    [1] = { ENCODER_CCW_CW(UG_VALD, UG_VALU) },
    [2] = { ENCODER_CCW_CW(KC_VOLD, KC_VOLU) },
    [3] = { ENCODER_CCW_CW(KC_TRNS, KC_TRNS) },
};
#endif
