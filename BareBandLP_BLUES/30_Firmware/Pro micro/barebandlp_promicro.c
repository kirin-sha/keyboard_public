// Copyright 2026 Kirin-sha
// SPDX-License-Identifier: GPL-2.0-or-later
//
// BareBandLP BLUES 二重マトリクス（duplex matrix）読み取り
//   行 0〜5 : COL2ROW 側。ROW を Low にして COL を読む（左手側）
//   行 6〜11: ROW2COL 側。COL を Low にして ROW を読む（右手側と4 方向スイッチ）
// ピンは config.h の DUPLEX_ROW_PINS / DUPLEX_COL_PINS で指定する。

#include "quantum.h"
#include "matrix.h"
#include <string.h>

#define DUPLEX_ROWS (MATRIX_ROWS / 2)

static const pin_t row_pins[] = DUPLEX_ROW_PINS;
static const pin_t col_pins[] = DUPLEX_COL_PINS;

_Static_assert(sizeof(row_pins) / sizeof(row_pins[0]) == DUPLEX_ROWS, "DUPLEX_ROW_PINS の数は MATRIX_ROWS の半分にしてください");
_Static_assert(sizeof(col_pins) / sizeof(col_pins[0]) == MATRIX_COLS, "DUPLEX_COL_PINS の数は MATRIX_COLS と同じにしてください");

static inline void select_line(pin_t pin) {
    setPinOutput(pin);
    writePinLow(pin);
}

static inline void release_line(pin_t pin) {
    setPinInputHigh(pin);
}

void matrix_init_custom(void) {
    for (uint8_t i = 0; i < DUPLEX_ROWS; i++) release_line(row_pins[i]);
    for (uint8_t i = 0; i < MATRIX_COLS; i++) release_line(col_pins[i]);
}

bool matrix_scan_custom(matrix_row_t current_matrix[]) {
    matrix_row_t next[MATRIX_ROWS] = {0};

    // COL2ROW 側（行 0〜5）
    for (uint8_t r = 0; r < DUPLEX_ROWS; r++) {
        select_line(row_pins[r]);
        matrix_output_select_delay();
        for (uint8_t c = 0; c < MATRIX_COLS; c++) {
            if (readPin(col_pins[c]) == 0) next[r] |= (MATRIX_ROW_SHIFTER << c);
        }
        release_line(row_pins[r]);
        matrix_output_unselect_delay(r, next[r] != 0);
    }

    // ROW2COL 側（行 6〜11）
    for (uint8_t c = 0; c < MATRIX_COLS; c++) {
        bool pressed = false;
        select_line(col_pins[c]);
        matrix_output_select_delay();
        for (uint8_t r = 0; r < DUPLEX_ROWS; r++) {
            if (readPin(row_pins[r]) == 0) {
                next[r + DUPLEX_ROWS] |= (MATRIX_ROW_SHIFTER << c);
                pressed = true;
            }
        }
        release_line(col_pins[c]);
        matrix_output_unselect_delay(c, pressed);
    }

    bool changed = memcmp(current_matrix, next, sizeof(next)) != 0;
    if (changed) memcpy(current_matrix, next, sizeof(next));
    return changed;
}
