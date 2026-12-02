# 10_PCB（メイン PCB）

BareBandLP BLUES のメイン PCB（KiCad）と、JLCPCB 用の製造データ（`production/`）です。

## 中身

| ファイル・フォルダ | 内容 |
| --- | --- |
| `BBLP_BLUES_PCB.kicad_pro`、`.kicad_sch`、`.kicad_pcb` | KiCad のプロジェクト（回路図・PCB） |
| `fp-lib-table`、`sym-lib-table` | `90_Library` を相対パスで読み込むためのライブラリ設定 |
| `production/` | JLCPCB 用の製造データ（下の表） |
| `BareBandLP_layout_kle.json` | キー配列のデータ（KLE 形式）。下の「補足」を見てください |
| `sw_positions.py` | JLCPCB 実装用の位置・向きの補正スクリプト。下の「使い方」を見てください |

### production

| ファイル | 内容 |
| --- | --- |
| `BBLP_BLUES_PCB.zip` | ガーバーとドリルのデータ |
| `bom.csv` | 部品表（BOM） |
| `positions.csv` | KiCad が出した部品の位置（CPL）。補正前のものです |
| `positions_corrected.csv` | `sw_positions.py` で補正した CPL。JLCPCB にはこちらをアップロードします |
| `designators.csv`、`netlist.ipc` | 参照名の一覧とネットリスト |

## 使い方

KiCad が出す `positions.csv`（Position File）をそのまま JLCPCB の PCBA に出すと、スイッチ（CherryMX / Choc コンボソケット、LCSC C41430893）の位置と向きがプレビューでずれます。`sw_positions.py` は `positions.csv` を補正して、別のファイルに書き出します。

### 実行のしかた

```
python3 sw_positions.py BBLP_BLUES_PCB.kicad_pcb production/positions.csv production/positions_corrected.csv
```

- 入力: `BBLP_BLUES_PCB.kicad_pcb` と、KiCad から出した `positions.csv`（列は Designator, Mid X, Mid Y, Rotation, Layer）です。
- 出力: 補正後の CSV です。元の `positions.csv` は書き換えません。Python 3 の標準ライブラリだけで動きます。
- 補正後の CSV を、JLCPCB の CPL としてアップロードします。

### 何を変えるか

| 対象 | 変更 |
| --- | --- |
| SW 行（`SW*`） | 向き: 0°→180°、+15°（15）→165°、−15°（345）→195°。位置: `.kicad_pcb` のフットプリント原点を基準にして、角度ぶん回した補正ベクトル（X −0.6285mm、Y +3.81mm）を足します。入力 CSV の SW 行の Mid X / Mid Y は使いません |
| U2（74AHCT1G125） | 向きを 270° にします |
| SW・D 系（`SW1`〜、`D1`〜）の Layer | KiCad は top と出しますが、bottom に書き換えます |
| それ以外の行 | 変更しません（Layer 列も同じです） |

## 補足

`BareBandLP_layout_kle.json` は、キー配列を [Keyboard Layout Editor](https://www.keyboard-layout-editor.com/)（KLE）の形式で書いたファイルです。KLE の「Raw data」に読み込むと、配列を確認できます。キー名は PCB のスイッチの参照名（SW1〜SW72）に対応しています。

## 注意

- `sw_positions.py` は、SW・D 系以外の Layer（top / bottom）を変えません。実際の実装面と合っているかは、別に確認してください。
- 設計角度が 0°・±15° 以外のスイッチがあると、位置だけ補正して向きはそのままにし、警告を出します。そのときは JLCPCB のプレビューで実測して、スクリプト冒頭の `ROTATION_MAP` に追記してください。
- `.kicad_pcb` に無い SW があると、その行は補正せずに警告を出します。
- 出力は UTF-8（BOM なし）、改行は CRLF です。入力の BOM は読み飛ばします。
- インジケータ LED（`IND_LED1`、SML-811 のリバースマウント）の部品タイプは「スルーホール」にしています。「SMD」にすると、JLCPCB の PCBA で「エコノミック」が選べなくなるためです。

## ライセンス

- Kirin-sha が作成した部分は MIT License です（[`LICENSE`](https://github.com/kirin-sha/keyboard_public/blob/main/BareBandLP_BLUES/LICENSE)）。
- PCB が使っている第三者のフットプリントなどは、[`90_Library/README.md`](https://github.com/kirin-sha/keyboard_public/tree/main/BareBandLP_BLUES/90_Library) と [`THIRD_PARTY_NOTICES.md`](https://github.com/kirin-sha/keyboard_public/blob/main/BareBandLP_BLUES/THIRD_PARTY_NOTICES.md) を見てください。
