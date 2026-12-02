# BareBandLP BLUES

Kirin-sha の自作キーボード BareBandLP BLUES の設計データです。KiCad 10 で作成しています。
キーボードの紹介は [`BBLP_BLUES_index.html`](00_Document/BBLP_BLUES_index.html)、組み立て方は [`BBLP_BLUES_guide.html`](00_Document/BBLP_BLUES_guide.html)（ビルドガイド）を見てください。

## 中身

| フォルダ | 内容 |
| --- | --- |
| [`00_Document`](https://github.com/kirin-sha/keyboard_public/tree/main/BareBandLP_BLUES/00_Document) | 紹介ページ、ビルドガイド、シミュレータなどのページ |
| [`10_PCB`](https://github.com/kirin-sha/keyboard_public/tree/main/BareBandLP_BLUES/10_PCB) | メイン PCB（回路図・PCB）。製造データは `production/` |
| [`20_Case`](https://github.com/kirin-sha/keyboard_public/tree/main/BareBandLP_BLUES/20_Case) | ケース。ボトム、SW プレート、デコレーションプレート、パッチプレートの KiCad / SolidCraft / STEP ファイル |
| [`30_Firmware`](https://github.com/kirin-sha/keyboard_public/tree/main/BareBandLP_BLUES/30_Firmware) | ファームウェア（BMP BOOST / ZMK / Pro micro / RP2040） |
| [`90_Library`](https://github.com/kirin-sha/keyboard_public/tree/main/BareBandLP_BLUES/90_Library) | フットプリント、シンボル、3D モデル |

使っている部品のライブラリと 3D モデルは、KiCad に付属する標準ライブラリを除き、すべてこのリポジトリに入っています。KiCad 10 をインストールすれば、追加で入手するものはありません。参照のしかたは [`90_Library`](https://github.com/kirin-sha/keyboard_public/tree/main/BareBandLP_BLUES/90_Library) を見てください。

## ライセンス

- Kirin-sha が作成した部分: [MIT License](https://github.com/kirin-sha/keyboard_public/blob/main/BareBandLP_BLUES/LICENSE)。ただし、次のフォルダは別のライセンスです。
  - `30_Firmware/RP2040`、`30_Firmware/Pro micro`（QMK 版のソース）: GPL-2.0-or-later（QMK に合わせています）。
- ビルド済みのファームウェア（`.uf2`、`.hex`）: 含まれる第三者のソフトウェア（ZMK、Zephyr、vial-qmk など）のライセンスに従います。
- キースイッチとホットスワップソケットの 3D モデル（`90_Library/third-party/koktoh/…/keyswitch_model/`）と、それを変換した Configurator の 3D 表示: CC BY-NC-SA 4.0（非営利・継承）
- ノブとシャフトの 3D モデル（`90_Library/third-party/MakerWorld_Taro-Hayashi/`）: CC BY 4.0
- フォント（`00_Document/fonts/`）: SIL Open Font License 1.1
- PCB データに埋め込まれた KiCad 標準ライブラリのフットプリント: CC BY-SA 4.0（KiCad ライブラリの例外条項つき）
- そのほかの第三者データ: 各ライセンス（MIT など）

詳細は [THIRD_PARTY_NOTICES.md](https://github.com/kirin-sha/keyboard_public/blob/main/BareBandLP_BLUES/THIRD_PARTY_NOTICES.md) を参照してください。

## 免責事項

免責事項は、[リポジトリ直下の README](https://github.com/kirin-sha/keyboard_public/blob/main/README.md#免責事項) を参照してください。

## ☕ 寄付・支援

応援は [Ko-fi](https://ko-fi.com/kirinsha) で受け付けています（任意です）。作ったり、改造したり、販売したりしたときは、教えてもらえるとうれしいです。
