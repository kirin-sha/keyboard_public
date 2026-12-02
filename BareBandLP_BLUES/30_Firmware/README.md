# 30_Firmware（ファームウェア）

BareBandLP BLUES のファームウェアです。マイコンごとに 4 つのフォルダに分かれています（無線 2 系統、有線 2 系統）。
書き込む前に、まず自分のマイコンのフォルダを選んでください。

## 中身

| 使うマイコン | フォルダ | 書き込むファイル | キーマップの変更 |
| --- | --- | --- | --- |
| BMP BOOST（無線）・QMK 版 | [`BMP`](https://github.com/kirin-sha/keyboard_public/tree/main/BareBandLP_BLUES/30_Firmware/BMP) | `Kirin-sha_BareBandLP_single_config.bin`（config.bin） | Vial |
| BMP BOOST（無線）・ZMK 版 | [`ZMK`](https://github.com/kirin-sha/keyboard_public/tree/main/BareBandLP_BLUES/30_Firmware/ZMK) | `barebandlp_bmp_boost_zmk.uf2`（アルカリ電池）／`barebandlp_bmp_boost_zmk_eneloop.uf2`（エネループ） | ZMK Studio |
| Pro Micro（ATmega32U4）（有線） | [`Pro micro`](https://github.com/kirin-sha/keyboard_public/tree/main/BareBandLP_BLUES/30_Firmware/Pro%20micro) | `barebandlp_promicro_vial.hex` | Vial |
| RP2040 の Pro Micro 互換ボード（有線） | [`RP2040`](https://github.com/kirin-sha/keyboard_public/tree/main/BareBandLP_BLUES/30_Firmware/RP2040) | `barebandlp_rp2040_vial.uf2` | Vial |

`LICENSES/` には、ライセンス本文が入っています。

### BMP（BMP BOOST・QMK 版）

BLE Micro Pro のファームウェア上で動かす設定ファイルです。ビルドは要りません。

| ファイル | 内容 |
| --- | --- |
| `Kirin-sha_BareBandLP_single_config.bin` | 書き込み用の設定ファイル。config.bin にリネームして書き込み。配布の設定は、インジケータ LED とオートスリープ（10 分）を有効にしています |
| `Kirin-sha_BareBandLP_single_config.json` | 上の config.bin の元になる設定。ピン割り当て、LED 4 個、エンコーダなどが書いてあります |
| `keyboard.json` | bmp-vial-config-generator で自分用の config.bin を作るときのキーボード定義 |
| `default.bin` | 初期キーマップを戻すためのデータ（準備中） |
| `BareBandLP_BMP_default.vil` | 初期キーマップ。Vial の「File」→「Load saved layout」で読み込みます |

### ZMK（BMP BOOST・ZMK 版）

ZMK Firmware の設定一式と、ビルド済みの uf2 です。

| ファイル | 内容 |
| --- | --- |
| `barebandlp_bmp_boost_zmk.uf2` | アルカリ電池用 |
| `barebandlp_bmp_boost_zmk_eneloop.uf2` | エネループ（ニッケル水素電池）用。違うのは電池残量（%）の計算だけです |
| `settings_reset_bmp_boost_zmk.uf2` | ペアリング情報とキーマップの保存内容を消すとき用。書き込んだあと、通常の uf2 を書き直します |

### Pro micro（ATmega32U4・有線）と RP2040（有線）

どちらも vial-qmk 用のソースと、ビルド済みのファイルです。

| ファイル | 内容 |
| --- | --- |
| `barebandlp_promicro_vial.hex`（`Pro micro`）、`barebandlp_rp2040_vial.uf2`（`RP2040`） | ビルド済みのファームウェア。そのまま書き込めます |
| `keyboard.json` | キーボード定義（ピン、レイヤ数、アンダーグロー LED 4 個、エンコーダ、インジケータ LED など） |
| `config.h`、`rules.mk` | 二重マトリクス用の設定（ピン割り当てなど） |
| `barebandlp_promicro.c`、`barebandlp_rp2040.c` | 二重マトリクスを読む処理 |
| `keymaps/vial/` | Vial 用のキーマップ（`keymap.c`、`vial.json`、設定ファイル） |

## 補足

各版の設定です。

- `VIAL_INSECURE = yes`：Vial のロック解除の操作を不要にしています（有線の 2 版）。
- RKJXT1F42001 の中央ボタンは、上下左右に倒したときにも反応します。キーマップでは空欄にしています（Vial は `KC_NO`、ZMK Studio は `None`）。Ano Rotary Encoder の中央ボタンも同じキーの位置につながっているので、使うときは自分で割り当ててください。
- 初期キーマップでは、Caps Lock の位置のキーは、押すと半角／全角、長押しで左 Ctrl になります。
- スペースの長押しで、Fn レイヤ（レイヤ 1）に入ります。ブートローダーモードに入るキー、アンダーグローの操作、無線版では Bluetooth の接続先の切り替えが入っています。

## ライセンス

- `Pro micro`、`RP2040` のソースは GPL-2.0-or-later です（QMK に合わせています）。
- `ZMK` の設定は MIT です。ビルドした uf2 には ZMK、Zephyr などが含まれ、それぞれのライセンスに従います。
- `LICENSES/` に、ライセンス本文があります。

そのほかは、[`BareBandLP_BLUES` の README](https://github.com/kirin-sha/keyboard_public/blob/main/BareBandLP_BLUES/README.md#ライセンス) と [`THIRD_PARTY_NOTICES.md`](https://github.com/kirin-sha/keyboard_public/blob/main/BareBandLP_BLUES/THIRD_PARTY_NOTICES.md) を見てください。
