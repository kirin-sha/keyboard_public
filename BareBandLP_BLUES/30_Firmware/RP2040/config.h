// Copyright 2026 Kirin-sha
// SPDX-License-Identifier: GPL-2.0-or-later

#pragma once

// RP2040 Pro Micro 互換ボード ピン割り当て（Pro Micro の同じ位置のピン）
//   ROW0..5 : GP6(D7), GP21(B6), GP9(B5), GP8(B4), GP7(E6), GP5(C6)
//   COL0..7 : GP20(B3), GP26(F7), GP27(F6), GP28(F5), GP0(D3), GP1(D2), GP29(F4), GP22(B1 = COMA_PUSH)
//   エンコーダ A/B : GP2(D1) / GP3(D0)、アンダーグロー : GP4(D4)、インジケーター : GP23(B2)
#define DUPLEX_ROW_PINS { GP6, GP21, GP9, GP8, GP7, GP5 }
#define DUPLEX_COL_PINS { GP20, GP26, GP27, GP28, GP0, GP1, GP29, GP22 }

// リセットボタンのダブルタップでブートローダー（RPI-RP2 ドライブ）に入る
#define RP2040_BOOTLOADER_DOUBLE_TAP_RESET
#define RP2040_BOOTLOADER_DOUBLE_TAP_RESET_TIMEOUT 500U
