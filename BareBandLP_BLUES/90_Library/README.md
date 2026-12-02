# 90_Library（ライブラリ）

BareBandLP BLUES の PCB（KiCad）が使うフットプリント、シンボル、3D モデルです。
PCB データにはフットプリントが組み込んであるので、PCB を開いてガーバーを出すだけなら、ライブラリの設定は要りません。部品を置き直すときや、3D ビューで部品を表示するときに、このフォルダを使います。

## 中身

| フォルダ・ファイル | 内容 | 作者・ライセンス |
| --- | --- | --- |
| `kirin-lib.pretty/` | 自作フットプリント | Kirin-sha（MIT） |
| `kirin-lib.kicad_sym` | 自作シンボル（RKJXT1F42001、SS-12SDP2、ENCODER_ANO） | Kirin-sha（MIT） |
| `kirin-lib.3dshapes/` | 3D モデル（STEP）と、元データの SolidCraft ファイル | Kirin-sha（MIT）。参考にしたデータは [下の節](#kirin-lib3dshapes) |
| `third-party/` | 第三者のフットプリント・シンボル・3D モデル（使っている分だけ抜粋） | それぞれのライセンス（下の表） |

### kirin-lib.pretty

| ファイル | 内容 |
| --- | --- |
| `BareBandLP_Blues` | ロゴ |
| `ENCODER_ANO` | ANO Rotary Encoder（データシートの寸法から作成。ピン 9 本と、固定用の爪の穴 6 個） |
| `ENCODER_ANO_Hole`、`ENCODER_ANO_Hole_36mm` | Ano Rotary Encoder 用の穴 |
| `RKJXT1F42001`、`RKJXT1F42001_Hole` | RKJXT1F42001（4 方向スイッチ付きのエンコーダ）と、その穴 |
| `SS-12SDP2` | スライドスイッチ（電源スイッチ） |
| `SML-811_ReverseMount` | インジケータ LED（SML-811 のリバースマウント。部品タイプは「スルーホール」） |

### kirin-lib.3dshapes

Kirin-sha が SolidCraft で作った、部品の簡略 3D モデルです（STEP 書き出し）。元データは `solidcraft/` の SolidCraft ファイルで、寸法はパラメータになっています。

**データシートから作った部品のモデル**

| ファイル | 部品 | 寸法の出典 |
| --- | --- | --- |
| `RKJXT1F42001.step` | ALPS RKJXT1F42001 | ALPS ALPINE カタログ RKJXT1F（p.398 外形寸法・取付穴寸法） |
| `SS-12SDP2.step` | NKK SS-12SDP2 | NKK Switches Series SS（H47 端子間隔・H48 外形寸法） |
| `SML-811_ReverseMount.step` | ROHM SML-811 系 リバースマウント LED | ROHM SML-811UTT86(C) データシート Rev.006（p.4 外形寸法図・p.11 推奨はんだ付けパターン） |

**ほかの 4 点（マイコン・コンスルー・USB コネクタ）**

| ファイル | 内容 |
| --- | --- |
| `BleMicroPro_PCB.step` | BLE Micro Pro（BMP）の基板 |
| `RAYTAC_MDBT50Q-1MV2.step` | BMP に載っている RAYTAC の BLE モジュール |
| `GCT_USB4510-03-1-A.step` | USB コネクタ（GCT USB4510-03-1-A） |
| `Conthrough_01x13_P2.54mm_H2.5mm.step` | コンスルー（13 ピン、2.54mm ピッチ、高さ 2.5mm） |

- この 4 点の寸法は、koktoh さんの [BrownSugar_KBD_KiCad_Library](https://github.com/koktoh/BrownSugar_KBD_KiCad_Library) の 3D モデル（`.wrl`、MIT）に基づいています。外形寸法を合わせるために参照しました。参考元のライセンス表記を `LICENSE_BrownSugar_KBD_KiCad_Library.txt` に残しています。
- `BleMicroPro_PCB` を除く 3 点のパラメータは、`README_BrownSugar_3D_parametric.txt` にあります。
- 使っているフットプリントは `third-party/koktoh/BrownSugar_KBD/BrownSugar_KBD.pretty/BleMicroPro.kicad_mod` です。

> [!NOTE]
> `kirin-lib.3dshapes` のモデルは、ケースや他の部品との**干渉確認用に大まかに作成したもの**です。
> 細部の形状は省略していて、干渉確認で見落としが出ないよう実物より大きめにしてある部分があります。
> 正確な寸法・形状は、以下のメーカー資料や公式の CAD データをご利用ください。
>
> | 部品 | 公式の CAD データ・資料 |
> | --- | --- |
> | ALPS ALPINE RKJXT1F42001 | [SnapMagic Search](https://www.snapeda.com/parts/RKJXT1F42001/ALPS/view-part/) / [カタログ（Mouser）](https://www.mouser.com/datasheet/2/15/rkjxt-1890304.pdf) |
> | NKK SS-12SDP2 | [SnapMagic Search](https://www.snapeda.com/parts/SS12SDP2/NKK%20Switches/view-part/) |
> | ROHM SML-811 系 | [ROHM 製品ページ（SML-811UT(C)）](https://www.rohm.co.jp/products/led/chip-leds-mono-color-type/automotive/sml-811ut_c_-product)（データシート・3D データ） |
>
> CAD データは各サイトの利用規約に従ってダウンロード・利用してください。

### third-party

使っている分だけを抜粋しています。出典と変更点は、各フォルダの `SOURCE.md` にあります。

| フォルダ | 使っているもの | 作者 | ライセンス |
| --- | --- | --- | --- |
| `Adafruit/` | Ano Rotary Encoder の 3D モデル | Adafruit Industries | MIT |
| `Salicylic_kbd_Library/` | スイッチ穴（`SW_Hole_…`）、ダイオード、電池ホルダ | Salicylic_acid3 | MIT |
| `isw-kbd-lib/` | MX / Choc V2 兼用のホットスワップソケット（`CherryMX_Choc_Hotswap_1u`、`_1u_narrow`） | is-watering | MIT |
| `koktoh/` | BLE Micro Pro（マイコン）とアンダーグロー LED（SK6812MINI-E）のフットプリント、スイッチ・キーキャップ・ソケットの 3D モデル | koktoh | MIT。ただしスイッチとソケットの 3D モデル（`keyswitch_model/`）は CC BY-NC-SA 4.0 |
| `MakerWorld_Taro-Hayashi/` | RKJXT1F42001 用のノブとシャフトの 3D モデル | Taro Hayashi | CC BY 4.0 |

改変した箇所は、`THIRD_PARTY_NOTICES.md` にまとめています。

## 補足

- PCB と `20_Case/kicad` は、このフォルダを相対パスで参照しています。PCB からは `${KIPRJMOD}/../90_Library/`、`20_Case/kicad` からは `${KIPRJMOD}/../../90_Library/` です。リポジトリをどこに置いても開けます。
- コンデンサ、抵抗、ダイオード、電池ボックスなどの汎用部品は、フットプリントも 3D モデルも KiCad 標準ライブラリ（`${KICAD10_3DMODEL_DIR}`）を使っています。

## ライセンス

- Kirin-sha が作成した部分は MIT License です（[`LICENSE`](https://github.com/kirin-sha/keyboard_public/blob/main/BareBandLP_BLUES/LICENSE)）。
- 第三者のデータは、上の表のライセンスに従います。ライセンス全文は各フォルダに入れています。まとめは、[`THIRD_PARTY_NOTICES.md`](https://github.com/kirin-sha/keyboard_public/blob/main/BareBandLP_BLUES/THIRD_PARTY_NOTICES.md) を見てください。
