# 20_Case（ケース）

ケース（ボトム、SW プレート、デコレーションプレート、パッチプレート）のデータです。

## 中身

| フォルダ・ファイル | 内容 |
| --- | --- |
| `kicad` | SW プレート（2mm / 3mm）とデコレーションプレート（Lo-Fi / Re-Mix）の KiCad データと STEP。**`solidcraft/model` を作るときの元データ**です |
| `solidcraft/template` | SolidCraft の元になる型（`BBLP_Template_…`）。キースイッチなどの穴を開ける前の状態です |
| `solidcraft/model` | 完成品の SolidCraft ファイル（`.solidcraft`）、穴あけのスクリプト `deco_holes.py`、加工ルールの図（`rules_…png`）。パッチプレートもここにあります |
| `solidcraft/model/step` | 発注に使う STEP ファイル（下の表） |
| `BBLP_BLUES_PCB.step` | PCB の 3D モデル |

### 発注に使う STEP

`solidcraft/model/step` に入っています。

| 部品 | ファイル |
| --- | --- |
| ボトム | `BBLP_Bottom_LoFi.step` / `BBLP_Bottom_ReMix.step` |
| SW プレート 2mm（Lo-Fi・Re-Mix 共通） | `BBLP_BLUES_Plate_2mm.step` |
| SW プレート 3mm（Re-Mix） | `BBLP_BLUES_Plate_3mm.step` |
| デコレーションプレート | `BBLP_BLUES_Deco_LoFi.step` / `BBLP_BLUES_Deco_ReMix.step` |
| デコレーションプレート（中央の丸い穴なし。エンコーダを付けない場合） | `BBLP_BLUES_Deco_LoFi_NoCircle.step` / `BBLP_BLUES_Deco_ReMix_NoCircle.step` |
| パッチプレート | `BBLP_PatchPlate_Thumb.step`（親指用） / `BBLP_PatchPlate_Arrow.step`（アローキー用） |

## 使い方

### SW プレートとデコレーションプレート

`kicad` の PCB（外形と穴）を STEP にして、`solidcraft/template` の型に `solidcraft/model/deco_holes.py` で穴を開けて作ります。加工ルールは `rules_…png` と、`deco_holes.py` の冒頭に書きました。同じ処理は、プレートビルダー（`00_Document/BBLP_BLUES_PlateBuilder.html`、テスト中）でも試せます。

### ボトム

KiCad のデータはありません。SolidCraft で直接作っています（`solidcraft/model` の `BBLP_Bottom_LoFi.solidcraft`、`BBLP_Bottom_ReMix.solidcraft`）。ルールは `rules_5_bottom_common.png` のとおりです。

### パッチプレート

こちらも SolidCraft で直接作っています（`BBLP_PatchPlate_…`）。外形は、はめる穴との隙間として片側 0.3mm 小さくしています（パラメータ `CL`）。

## 補足

### ファイル名の付け方

`頭_部品_ケース_補足` の順に書きます。ケース名は、ファイル名では `LoFi`・`ReMix` と書きます。

- `BBLP_BLUES_…`: この機体（BLUES）専用のデータ。PCB の形やキー配置の穴が入っているもの（KiCad のデータ、穴を開けた完成品、その STEP、PCB の 3D モデル）
- `BBLP_…`: BareBandLP シリーズで共通に使うデータ（穴を開ける前の型 `BBLP_Template_…`、ボトム `BBLP_Bottom_…`、パッチプレート `BBLP_PatchPlate_…`）
- 同じ部品は、KiCad・SolidCraft・STEP で拡張子とフォルダだけが違います（例: `kicad/BBLP_BLUES_Deco_LoFi.kicad_pcb` → `solidcraft/model/BBLP_BLUES_Deco_LoFi.solidcraft` → `solidcraft/model/step/BBLP_BLUES_Deco_LoFi.step`）

### デコレーションプレートの溝

デコレーションプレートの中央の溝は、展開図の端の線をスケッチに投影し、その線から寸法（`GB`）で位置を決めています。

## 注意

- `kicad` の中は、`${KIPRJMOD}/../../90_Library/…` の相対パスでライブラリを参照しています（1 階層深いため）。

## ライセンス

- Kirin-sha が作成した部分は MIT License です（[`LICENSE`](https://github.com/kirin-sha/keyboard_public/blob/main/BareBandLP_BLUES/LICENSE)）。
