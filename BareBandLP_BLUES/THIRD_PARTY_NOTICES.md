# Third-party notices / 第三者ライセンス表記

このリポジトリには、Kirin-sha が作ったもののほかに、下記の第三者の成果物（またはそれを改変したもの）が含まれます。
各ファイルにはそれぞれのライセンスが適用されます。ライセンス全文は各フォルダに同梱しています。

## 同梱しているもの

| 対象 | 出典 | 作者 | ライセンス | 改変 |
| --- | --- | --- | --- | --- |
| `90_Library/third-party/Adafruit/Adafruit_ANO.3dshapes/5001 ANO Rotary Encoder.step` | [Adafruit_CAD_Parts](https://github.com/adafruit/Adafruit_CAD_Parts) `5221 ANO Rotary Encoder` | Adafruit Industries | MIT | あり（Kirin-sha がブレイクアウト基板を除きエンコーダ単体に加工） |
| `90_Library/third-party/Salicylic_kbd_Library/` | [KiCAD_FootPrint](https://github.com/Salicylic-acid3/KiCAD_FootPrint) | Salicylic_acid3 | MIT | なし（使用分のみ抜粋） |
| `90_Library/third-party/isw-kbd-lib/` | [isw-kbd-lib](https://github.com/is-watering/isw-kbd-lib) | is-watering | MIT | あり（BrownSugar_KBD の3Dモデルを割り当て） |
| `90_Library/third-party/koktoh/BrownSugar_KBD/`（下の `keyswitch_model/` を除く） | [BrownSugar_KBD_KiCad_Library](https://github.com/koktoh/BrownSugar_KBD_KiCad_Library) | koktoh | MIT | あり（BleMicroPro の3Dモデル参照を `kirin-lib.3dshapes` の STEP に変更。`SK6812MINI-E.wrl` を STEP に形式変換して `SK6812MINI-E.step` を追加し、`RGBLED_SK6812MINI-E_underglow` の3Dモデル参照をそれに変更。使用分のみ抜粋） |
| `90_Library/third-party/koktoh/BrownSugar_KBD/BrownSugar_KBD.3D/keyswitch_model/`（Lofree Wizard、Silent Alpaca、Choc・MX のホットスワップソケット） | [keyswitch_model](https://github.com/koktoh/keyswitch_model)（BrownSugar_KBD_KiCad_Library に submodule として入っているもの） | koktoh | [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) | なし（使用分のみ抜粋） |
| `90_Library/kirin-lib.3dshapes/` の `RKJXT1F42001.step`、`SS-12SDP2.step`、`SML-811_ReverseMount.step` | Kirin-sha が各メーカーのデータシートの寸法から SolidCraft で作った簡略モデル | Kirin-sha | MIT | —（新規作成） |
| `90_Library/kirin-lib.3dshapes/` の `BleMicroPro_PCB.step`、`Conthrough_01x13_P2.54mm_H2.5mm.step`、`GCT_USB4510-03-1-A.step`、`RAYTAC_MDBT50Q-1MV2.step` | Kirin-sha が SolidCraft で作った簡略モデル（BrownSugar_KBD_KiCad_Library の3Dモデルを寸法の参考にした） | Kirin-sha（参考元: koktoh） | MIT | —（新規作成。参考元のライセンス表記は同梱） |
| `90_Library/third-party/MakerWorld_Taro-Hayashi/knob_v2.step` | [MakerWorld「Skylight Knobs」](https://makerworld.com/ja/models/2022018-skylight-knobs) | [Taro Hayashi](https://makerworld.com/ja/@TaroHayashi) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | あり（3MF/STL を STEP に形式変換） |
| `90_Library/third-party/MakerWorld_Taro-Hayashi/Shaft [RKJXT1F42001].stp` | [MakerWorld「Rotary encoder knob, joystick cap and cover」](https://makerworld.com/ja/models/813137-rotary-encoder-knob-joystick-cap-and-cover) | [Taro Hayashi](https://makerworld.com/ja/@TaroHayashi) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | なし |
| `00_Document/fonts/BIZUDPGothic-Regular.js`、`BIZUDPGothic-Bold.js` | [BIZ UDPGothic](https://github.com/googlefonts/morisawa-biz-ud-gothic) | The BIZ UDGothic Project Authors | SIL Open Font License 1.1（`00_Document/fonts/OFL.txt`） | あり（ビルドガイドの PDF 書き出し用に、フォントを Base64 の JS に変換） |
| `00_Document/BBLP_BLUES_configurator.html` に埋め込んだ 3D 表示用のメッシュ | 上の koktoh（keyswitch_model を含む）、Adafruit、Taro Hayashi の 3D モデルと、KiCad 標準ライブラリの 3D モデル | 各作者 | 各モデルのライセンス（CC BY-NC-SA 4.0 のものは変換後も同じ） | あり（表示用のメッシュに変換。出典はページの「3D モデルの出典」にも記載） |

keyswitch_model の 3D モデルは CC BY-NC-SA 4.0（非営利・継承）です。MIT ではありません。作者の注意事項（[キースイッチの 3D モデルに関する注意事項](https://koktoh.hatenablog.com/entry/2023/07/01/031414)）では、販売目的の基板の KiCad の 3D モデルとして紐づけることや、プロモーション用のレンダリングに使うことは問題ないとされています。モデル自体の販売や、モデルから作った立体物の販売はできません。

## ファームウェア

### ビルド済みのファイルに含まれるもの

`30_Firmware` のビルド済みのファイルには、下記の第三者のソフトウェアが含まれます。ライセンス全文は `30_Firmware/LICENSES/` に同梱しています。

| 配布ファイル | 含まれるソフトウェア | 作者 | ライセンス | 全文 |
| --- | --- | --- | --- | --- |
| `30_Firmware/ZMK/*.uf2` | [ZMK Firmware](https://github.com/zmkfirmware/zmk) | The ZMK Contributors | MIT | `ZMK_MIT.txt` |
| 同上 | [Zephyr RTOS](https://github.com/zephyrproject-rtos/zephyr) と、そのモジュール | Zephyr Project の各貢献者 | Apache-2.0（モジュールはそれぞれのライセンス） | `Zephyr_Apache-2.0.txt` |
| 同上 | [zmk-component-bmp-boost](https://github.com/sekigon-gonnoc/zmk-component-bmp-boost) | sekigon-gonnoc | MIT | `zmk-component-bmp-boost_MIT.txt` |
| 同上 | [zmk-feature-non-lipo-battery-management](https://github.com/sekigon-gonnoc/zmk-feature-non-lipo-battery-management) | sekigon-gonnoc | MIT | `zmk-feature-non-lipo-battery-management_MIT.txt` |
| 同上 | [zmk-dynamic-keymapper](https://github.com/alektor-diy/zmk-dynamic-keymapper) | アレくとーる | MIT | `zmk-dynamic-keymapper_MIT.txt` |
| `30_Firmware/RP2040/*.uf2`、`30_Firmware/Pro micro/*.hex` | [vial-qmk](https://github.com/vial-kb/vial-qmk)（QMK Firmware を元にしたもの） | QMK と Vial の各貢献者 | GPL-2.0（一部のファイルは GPL-3.0、Modified BSD など） | `GPL-2.0.txt`、`GPL-3.0.md`、`Modified_BSD.md` |

`30_Firmware/BMP` の config.bin（`Kirin-sha_BareBandLP_single_config.bin`）と default.bin（準備中）は、キー配列と設定のデータだけです。BMP BOOST 本体のファームウェアは含みません。

### QMK 版のソースコード

QMK 版（Pro Micro 互換ボード用）のファームウェアは、GPL に従って配布します。対応するソースコードは次のとおりです。

- BareBandLP 固有のソース：`30_Firmware/RP2040`、`30_Firmware/Pro micro`
- ビルドに使った vial-qmk の版：[vial-kb/vial-qmk](https://github.com/vial-kb/vial-qmk/tree/dd43959ae5c08d8a28d38a1acf7b04e86b14a344) の `vial` ブランチ、コミット `dd43959ae5c08d8a28d38a1acf7b04e86b14a344`（2026-07-26）
  - サブモジュール（LUFA、ChibiOS、pico-sdk など）は、このコミットが指定している版です。

## KiCad 標準ライブラリ

コンデンサ、抵抗、ダイオード、電池ボックスなどのフットプリントと3Dモデルは、KiCad 標準ライブラリ（[KiCad Libraries](https://www.kicad.org/libraries/license/)、CC BY-SA 4.0 と、設計に使う場合の例外条項）のものです。

- フットプリントは、KiCad の仕様で PCB データ（`10_PCB/BBLP_BLUES_PCB.kicad_pcb`）に埋め込まれています。
- 3Dモデルは `${KICAD10_3DMODEL_DIR}` を参照していて、ファイルとしては同梱していません。PCB から書き出した `20_Case/BBLP_BLUES_PCB.step` と、Configurator の 3D 表示には、形を変換したものが入っています。

## 参照のみ（ページが読み込むライブラリ）

`00_Document` のページは、次のライブラリを CDN（jsDelivr）から読み込みます。このリポジトリには含めていません。

| ライブラリ | 使っているページ | 作者 | ライセンス |
| --- | --- | --- | --- |
| [three.js](https://github.com/mrdoob/three.js) 0.160.0 | Configurator、配置シミュレータ | three.js authors | MIT |
| [markdown-it](https://github.com/markdown-it/markdown-it) 13.0.2 | ビルドガイド | Vitaly Puzrin, Alex Kocharin | MIT |
| [minitype](https://www.npmjs.com/package/@minitype/minitype) 0.1.7 | ビルドガイドの「PDF をダウンロード」 | minitype の作者 | PolyForm Noncommercial License 1.0.0 |

minitype は非商用のライセンスですが、作者の README で「個人またはサークルによる同人活動を目的とした利用は、成果物の有償頒布を伴う場合を含めて許可されます」とされています。キリン舎の同人活動として、この条件で使っています。PDF を書き出す部分（`00_Document/guide-pdf.js`）をほかの目的で使う場合は、minitype のライセンスを確認してください。なお、生成した PDF 自体には minitype のライセンスは適用されません。
