---
title: BareBandLP BLUES ビルドガイド
heading: BareBandLP ==BLUES==
heading2: ビルドガイド
eyebrow: Build Guide · BareBandLP_BLUES-PCB Ver.1.00
specs:
  - キースイッチ：66〜72
  - 対応スイッチ：MX / Choc V2
  - マイコン：BMP BOOST or Pro Micro 互換ボード
  - 電源：単 4 × 1〜2 本 or 有線接続
  - ケース：Re-Mix / Lo-Fi
footer: BareBandLP BLUES ビルドガイド · キリン舎 KIRIN-SHA
date modified: 金曜日, 11月 27日 2026, 11:30:30 午後
---

> [!photo] 左上が Re-Mix、右下が Lo-Fi。
> ![BareBandLP BLUES の実機。左上が Re-Mix、右下が Lo-Fi](attachment/eyecatch_5.jpg)

> [!note] アフィリエイトリンクについて
>
> このガイドには、Amazon や楽天などのアフィリエイトリンクが含まれています。
>
> Amazon のアソシエイトとしてキリン舎は適格販売により収入を得ています。

# このガイドについて

BareBandLP BLUES（PCB Ver.1.00）を組み立て、キーボードとして動作するまでの手順を案内します。

作業を始める前にご一読ください。

> [!photo] 組み立ての流れ
> ![組み立ての流れ](attachment/guide_flow.png)

わからないところは、はんだ付けする前に [[#問い合わせ先]] までご連絡ください。

# 特徴

## PCB

- 無線（BMP BOOST）／有線（Pro Micro 互換ボード）から選択可能
- MX・Choc V2 キースイッチ選択可能
	- MX 用のホットスワップソケット実装済み
	- Re-Mix では部分的に併用可能
- 4 方向スイッチ付きのエンコーダ（任意）
	- ケースによって使用するエンコーダが異なる
		- Re-Mix：RKJXT1F42001
		- Lo-Fi：Ano Rotary Encoder
- マイコンの取り付けはコンスルー使用可能
	- 高さ 2.5mm／6.0mm から選択
- 単 4 電池を載せるかキースイッチを付けるか選択可能
	- 単 4 電池 2 本：66 キー
	- 単 4 電池 1 本：69 キー
	- 単 4 電池 0 本：72 キー
- アンダーグロー LED あり
	- USB の 5V で光るため、有線接続時のみ

> [!photo] 電池の本数とキーの数
> ![電池の本数とキーの数](attachment/battery_keys.jpg)
> 画像：BareBandLP BLUES Configurator の 3D 表示

> [!photo] PCB 表面・裏面の各部の名称
> ![PCB 表面](attachment/pcb_parts_front.jpg)
> ![PCB 裏面](attachment/pcb_parts_back.jpg)
> 画像：BareBandLP BLUES Configurator の 3D 表示

## ケース

- アルミ板金ケース
	- ボトム、スイッチプレート（以下、SW プレート）、デコレーションプレートの 3 ピース構造
		- 最小 2 ピースで構成可能（ボトム、SW プレート）
- ラバーバンドマウント
	- ソレノイドテープとラバーバンドで PCB を固定
	- ラバーバンドは滑り止めとしても機能
- ネジ不使用

> [!photo] ケースの分解図
> ![ケースの分解図](attachment/exploded_lofi.jpg)
> 画像：BareBandLP BLUES Configurator の 3D 表示

### 構造上の注意点

キースイッチの爪は SW プレートに引っ掛かりません。爪は MX なら約 1.5mm、Choc V2 なら約 1.2mm の板に掛かるように作られていますが、BareBandLP の SW プレートは 2〜3mm 厚あるためです。そのため、キーキャップを外そうとすると、高い確率でスイッチも一緒に抜けます。

通常は、ソケットがスイッチを保持しているので、抜けることはありません。

## バリエーション

- Re-Mix
	- 主に MX スイッチを使用
	- 親指キー／アローキーを Choc V2 にして低くできる
	- 重ね順が上 2mm＋下 3mm なら、全キー MX 専用
	- RKJXT1F42001 を取り付け可能
		- 中央ボタン（センタープッシュ）は使用不可
- Lo-Fi
	- ロープロファイルスイッチ（Choc V2）を採用した薄型キーボード
	- Ano Rotary Encoder を取り付け可能

> [!photo] 左：Re-Mix、右：Lo-Fi
> ![Re-Mix](attachment/case_remix_choc.jpg)
> ![Lo-Fi](attachment/case_lofi.jpg)
> 画像：BareBandLP BLUES Configurator の 3D 表示

# 構成を選ぶ

BareBandLP BLUES はケース、マイコン、エンコーダなどを組み合わせて作ります。必要な部品が変わるので、部品をそろえる前に構成を決めてください。

ケース（Re-Mix / Lo-Fi）とマイコン（無線 / 有線）は独立して選べるので、4 つのパターンから選べます。Re-Mix では、SW プレートの重ね順で Choc V2 併用か、全キー MX 専用かも選べます。また、Choc V2 併用なら、パットプレートを道入することで親指キー／アローキーを MX にするか、Choc V2 にするかも選べます。

構成は [BareBandLP BLUES Configurator](BBLP_BLUES_configurator.html) でシミュレーションできます。Configurator で組み合わせると、3D の見本と、必要なパーツの一覧と購入先が表示されます。

> [!photo] Configurator の画面
> ![Configurator の画面](attachment/configurator_case.png)
> ![パーツ一覧タブ](attachment/configurator_parts.png)

## 1. ケース：Re-Mix / Lo-Fi

|  | Re-Mix | Lo-Fi |
| ------------------------ | ----------------------------- | ----------------------------------- |
| キースイッチ | MX（重ね順が上 3mm＋下 2mm なら、親指キー／アローキーは Choc V2 も可） | Choc V2 |
| SW プレート | 2 枚：2mm + 3mm（重ね順は [[#6. プレートの重ね順：全キー MX / Choc V2 併用|6. プレートの重ね順]] で選ぶ） | 1 枚：2mm |
| デコレーションプレート中央の穴 | 直径 25mm | 直径 36mm |
| マイコンの取り付け | コンスルー 高さ 6.0mm（2.5mm も可） | コンスルー 高さ 2.5mm（6.0mm も可） |
| 4 方向スイッチ付きのエンコーダ（任意） | RKJXT1F42001 | Ano Rotary Encoder（RKJXT1F42001 も可） |
| ケースを固定するハネナイトテープ | 厚さ 3mm（裏面・表面） | 厚さ 3mm（裏面）＋厚さ 1mm（表面） |
| ケース高さ<br>※デコレーションプレート装着時 | 16.25mm | 11.25mm |

> [!photo] Re-Mix と Lo-Fi の断面比較
> ![Re-Mix と Lo-Fi の高さの比較](attachment/section_lofi_remix.jpg)
> 画像：BareBandLP BLUES Configurator の 3D 表示

## 2. マイコン：無線 / 有線

- 無線：BMP BOOST
- 有線：Pro Micro 互換ボード

### 有線のマイコン：ATmega32U4 / RP2040

容量に余裕がある RP2040 を推奨します。ATmega32U4 のボードでも動きますが、下の制限があります。

- `ATmega32U4` の場合、ファームウェアの容量に余裕がありません。アンダーグローを有効化するため、機能を一部制限しています。
	- レイヤ 3 枚まで
	- アンダーグローの光り方が Solid/Breath/RainbowSwirl の 3 種類のみ
	- Vial のタップダンス、コンボ、Alt リピートキーの登録数の上限が 4 つずつ
	- QMK Settings タブなし
		- タッピング時間などを Vial から調整できない
	- ワンショットキーが使えない
		- 押して離したあと、次に押した 1 キー（またはレイヤ）にだけ効く機能のこと
- `RP2040` では、容量を理由に機能を制限していません。

| ボード                                                                                                                                                                                                         | マイコン       | 推奨     | 備考                                                                                        |
| ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | ------ | ----------------------------------------------------------------------------------------- |
| RP2040 系の Pro Micro 互換ボード（[Elite-Pi](https://keeb.io/collections/diy-parts/products/elite-pi-usb-c-pro-micro-replacement-rp2040)、[Adafruit KB2040](https://learn.adafruit.com/adafruit-kb2040/overview) など） | RP2040     | **推奨** | ファームウェアが ATmega32U4 版と別になります。<br>AliExpress で安く買えますが、注意事項があります（[[#Pro Micro 互換ボードの注意事項]]） |
| [key micro](https://booth.pm/ja/items/3647370)（a bit keys）                                                                                                                                                  | ATmega32U4 | 可      | Type-C。コンスルーをはんだ付けなしで使用可能               |
| [Type-C 版 Pro Micro](https://shop.talpkeyboard.com/products/promicro-atmega32u4mu-5v16mhz-usb-c?ref=kirinsha)                                                                                               | ATmega32U4 | 可      | PCB 外形からコネクタがはみ出ますが、使用に問題はありません                                                               |
| [Elite-C](https://keeb.io/products/elite-c-low-profile-version-usb-c-pro-micro-replacement-atmega32u4)                                                                                                      | ATmega32U4 | 非推奨    | 使えるはずですが、筆者の環境ではうまく動かないことがありました。原因は分かっていませんが、なるべく避けてください                                  |

## 3. 上部の左右 3 キー：キー / 単 4 電池

`無線の場合のみ` 上部の左 3 キーと右 3 キーは、それぞれ単 4 電池ホルダに替えられます。電池は 1 本でも動きます。

| 電池の本数 | 電池ホルダにする位置 | キーの数 |
| --- | --- | --: |
| 2 本 | 上部の左右 3 キーとも | 66 |
| 1 本 | 上部の左右どちらかの 3 キー | 69 |
| 0 本（有線） | なし（すべてキー） | 72 |

## 4. エンコーダ：RKJXT1F42001＋ノブ / Ano Rotary Encoder / なし

- 4 方向スイッチ付きのエンコーダを 1 つ付けられます。
	- Re-Mix は RKJXT1F42001 のみ使用可能です。
	- Lo-Fi でも RKJXT1F42001 を付けられますが、見た目の点でおすすめしません。
- RKJXT1F42001 を使う場合はノブが必要です。また、部品の構造上、中央ボタン（センタープッシュ）はキーマップで無効にする必要があります。
	- ご自身で用意するノブには、次のようなものがあります。
		- [天窓ノブ24mm＋Cannonball LL用ステム / はやしたろうさん](https://tarohayashi.booth.pm/items/7611316)
		- [RKJXT1F42001用ノブ(黒)（＋カバー） / 堕落猫さん](https://booth.pm/ja/items/5074157)
- エンコーダを付けない場合は、デコレーションプレートを中央の穴のない版（nocircle）にすると、すっきりするのでおすすめです。

## 5. マイコンの取り付け：コンスルー 2.5mm / コンスルー 6.0mm

| 取り付け方          | はんだ付け         | 使える構成            | 備考                                                                        |
| -------------- | ------------- | ---------------- | ------------------------------------------------------------------------- |
| コンスルー 高さ 2.5mm | マイコン側に必要な場合あり | Re-Mix<br>Lo-Fi  | フタに載せると USB が差さらない（[[#無印良品のフタに載せて使う]]）                                           |
| コンスルー 高さ 6.0mm | マイコン側に必要な場合あり | Re-Mix<br>Lo-Fi も可 | フタに載せて有線で使える（[[#無印良品のフタに載せて使う]]） |

- 必要なピン数は、無線（BMP BOOST）が 13 ピン × 2 列、有線（Pro Micro 互換ボード）が 12 ピン × 2 列です。6.0mm の 12 ピン・13 ピンは市販されていないので、3〜6 ピンを組み合わせて 2 列分そろえます。
- Lo-Fi で 6.0mm にすると、マイコンがデコレーションプレートより高くなります。

> [!photo] コンスルーの組み合わせ
> ![コンスルーの組み合わせ](attachment/conthrough_combo.png)

## 6. プレートの重ね順：全キー MX / Choc V2 併用

`Re-Mix のみ` 2 枚の SW プレート（2mm と 3mm）の重ね順を選びます。

| 重ね順 | 上 3mm＋下 2mm | 上 2mm＋下 3mm |
| ------------------ | ---------------------------------------------- | ------------------------------ |
| 呼び方 | Choc V2 併用 | 全キー MX 専用 |
| PCB 側（下）のプレート | 2mm | 3mm |
| 表側（上）のプレート | 3mm | 2mm |
| 親指キー／アローキー | MX または Choc V2 を選べる | MX のみ |
| パッチプレート | MX にするキーに使う | 不要 |

> [!note] 重ね順を変更するとき
>
> 上 3mm＋下 2mm の重ね順では、パッチプレートで親指キー・アローキーの MX⇔Choc V2 の切替が容易に行えます。
>
> 上 2mm＋下 3mm の重ね順では Choc V2 は使えず、すべてのキーが MX になります。親指キー・アローキーを Choc V2 に変更するには、一度すべてのキースイッチを外し、プレートの順序を入れ替える必要があります。

- 上 3mm＋下 2mm：3mm プレートは、親指キー／アローキーの位置が空いています。ここには Choc V2 スイッチが入ります。
	- 親指キーとアローキーは、パッチプレートを使うかどうかを、それぞれ別々に選べます。
	- **パッチ無（Choc V2）**：ロープロファイルの Choc V2 スイッチにして、一段低くします。Choc V2 用のホットスワップソケットをはんだ付けします（MX 用のソケットは PCB に実装済みのため、はんだ付け不要です）。
	- **パッチ有（MX）**：ほかのキーと同じ MX スイッチにします。空いた位置に、パッチプレートをはめます。パッチプレートは、親指用（1.25u×3）を 2 枚、アローキー用を 1 枚使います。必要な分だけ使うこともできます。
- 上 2mm＋下 3mm：全キーが MX スイッチです。パッチプレートは使用できません。
- Lo-Fi はキースイッチがすべて Choc V2 で、SW プレートは 2mm の 1 枚です。重ね順の選択はなく、パッチプレートも使いません。

> [!photo] Re-Mix の親指キー／アローキーの位置（上 3mm＋下 2mm でパッチ有にする場合）
> ![Re-Mix のパッチプレート](attachment/remix_patchplate.jpg)
> 画像：BareBandLP BLUES Configurator の 3D 表示

## 7. アンダーグロー：付ける / 付けない

- PCB 裏面の 4 か所に LED（SK6812MINI-E）をはんだ付けします。
- USB 経由の電力（5V）を使用しているため、有線接続のときだけ光ります。
- 光は PCB 裏面からボトム上面を照らします。暗いところで、スリットのすき間から少しだけ漏れて見える程度の明かりです。ボトムの色が明るいと比較的よく反射するので、光が見えやすくなります。

> [!photo] スリットから漏れるアンダーグロー
> ![アンダーグロー](attachment/underglow.jpg)
> 画像：BareBandLP BLUES Configurator の 3D 表示「暗い部屋で見る」

## はんだ付けなしで組める構成

ここまでの選択肢でオプションを 1 つも使わなければ、はんだ付けなしで組めます。つまり、有線＋Re-Mix＋全キー MX（親指キー／アローキーはパッチ有）＋エンコーダなし＋アンダーグローなしで、コンスルーをはんだ付けせずに使えるマイコン（key micro など）を使う構成です。重ね順は、どちらでも構いません。

## 無印良品のフタに載せて使う

[重なる竹材長方形ボックス フタ（Amazon）](https://www.amazon.co.jp/dp/B0BLN55W1K?th=1&linkCode=ll2&tag=kirinsha05-22) の横幅に合わせて設計しています。

リストレストなどのアクセサリーを一緒に載せて使うことで一体感が出ます。また、奥／手前の片側にクッションなどを敷いて、トレイ（フタ）ごとチルト／逆チルトに傾斜をつけることもできます。リストレストの選び方は [[#フタに載せるときの配置とリストレスト]] を参照してください。

- 有線接続で使用する場合、==高さ 6.0mm のコンスルー==を使用する必要があります。
	- 2.5mm のコンスルーではマイコンの位置が低く、フタに載せた状態では USB ケーブルのコネクタが差さりません。
- 6.0mm のコンスルーのそろえ方は [[#5. マイコンの取り付け：コンスルー 2.5mm / コンスルー 6.0mm|5. マイコンの取り付け]] を参照してください。
- 無線接続の構成の場合、USB を使うのは、ファームウェアや設定の書き込みと、Vial や ZMK Studio でのキーマップ編集のときだけです。そのときだけフタから取り出して有線接続すれば済むので、高さ 2.5mm のコンスルーでも問題ありません。

# 必要な部品

## 一覧

組み立てに使う部品の全体です。[[#構成を選ぶ]] で決めた組み合わせによって必要なものが変わります。選んだ組み合わせの正確な数と購入先は、[Configurator](BBLP_BLUES_configurator.html) の「パーツ一覧」タブでも確認できます。

| 部品 | 数量 | `無線` +`Re-Mix` | `有線` +`Re-Mix` | `無線` +`Lo-Fi` | `有線` +`Lo-Fi` | 入手 |
| ---- | --: | ---- | ---- | ---- | ---- | ---- |
| メイン PCB（PCBA 済み） | 1 | ○ | ○ | ○ | ○ | キット |
| BMP BOOST | 1 | ○ |  | ○ |  | ご自身で |
| Pro Micro 互換ボード | 1 |  | ○ |  | ○ | ご自身で |
| コンスルー | 2 列分 | ○ | ○ | ○ | ○ | ご自身で |
| スライドスイッチ | 1 | ○ | △ | ○ | △ | 無線オプション／ご自身で |
| 単 4 電池ホルダ | 1〜2 | ○ |  | ○ |  | 無線オプション／ご自身で |
| 単 4 電池 | 1〜2 | ○ |  | ○ |  | ご自身で |
| RKJXT1F42001 | 1 | △ | △ | △ | △ | ご自身で |
| Ano Rotary Encoder | 1 |  |  | △ | △ | ご自身で |
| エンコーダ用ノブ | 1 | △ | △ | △ | △ | ご自身で |
| アンダーグロー用 LED | 4 | △ | △ | △ | △ | ご自身で |
| キースイッチ | 66〜72 | ○ | ○ | ○ | ○ | ご自身で |
| Choc V2 用ソケット | スイッチと同数 | △ | △ | ○ | ○ | ご自身で |
| キーキャップ | 66〜72 | ○ | ○ | ○ | ○ | ご自身で |
| ケース一式 | 1 | ○ | ○ | ○ | ○ | ご自身で発注 |
| パッチプレート | 1〜3 | △ | △ |  |  | パッチプレートオプション／ご自身で発注 |
| ラバーバンド | 4 | ○ | ○ | ○ | ○ | ご自身で |
| ハネナイトテープ 3mm 厚 | 適量 | ○ | ○ | ○ | ○ | ご自身で |
| ハネナイトテープ 1mm 厚 | 適量 |  |  | ○ | ○ | ご自身で |

表の「○」は必要、「△」は選んだ構成によって必要です。

- メイン PCB は PCBA 済みです。
- コンスルーは、無線が 13 ピン、有線が 12 ピンです。高さは構成で異なります（[[#5. マイコンの取り付け：コンスルー 2.5mm / コンスルー 6.0mm]]）。
- スライドスイッチは、有線では任意です。
- RKJXT1F42001 は任意です。Lo-Fi でも付けられますが、見た目の点でおすすめしません。
- Ano Rotary Encoder は任意です。
- エンコーダ用ノブは RKJXT1F42001 を使う場合に必要です（例は [[#4. エンコーダ：RKJXT1F42001＋ノブ / Ano Rotary Encoder / なし|4. エンコーダ]]）。
- アンダーグロー用 LED（SK6812MINI-E）は任意です。有線のときだけ光ります。
- キースイッチ（MX または Choc V2）の数は、電池ホルダの数で決まります（[[#3. 上部の左右 3 キー：キー / 単 4 電池]]）。
- パッチプレートは、Re-Mix で重ね順を上 3mm＋下 2mm にして、親指キー／アローキーをパッチ有（MX）にする場合に必要です（親指用 2 枚、アローキー用 1 枚）。上 2mm＋下 3mm では不要です。
- Choc V2 用ホットスワップソケットは、親指キー／アローキーを Choc V2 にする場合に必要です。
- ケース一式とは、ボトム、SW プレート、デコレーションプレートです。

## キット / オプション

キリン舎で頒布するものです。表の「○」はそのキット・オプションに入っている部品です。

### 一覧

| 部品 | 数量 | PCB キット | 無線オプション | パッチプレート | 備考 |
| --------------------------------- | --: | --- | --- | ------- | ------------------------------------------------------------- |
| BareBandLP BLUES メイン PCB（PCBA 済み） | 1 | ○ |  |  | 裏面部品と MX 用ソケットは実装済み |
| スライドスイッチ | 1 |  | ○ |  |  |
| 単 4 電池ホルダ | 2 |  | ○ |  |  |
| パッチプレート | 1 組 |  |  | ○ | Re-Mix 用。色は黒/マット |

### PCB キット

- BareBandLP BLUES メイン PCB（PCBA 済み）

### オプション _ 無線

- スライドスイッチ 1 個
- 電池ホルダ 2 個

### オプション _パッチプレート

- パッチプレート 1 組
	- アローキー用 ( 黒/マット ) 1 個
	- 親指キー用 ( 黒/マット ) 2 個

## ご自身で準備

表の「○」は必要、「△」は選んだ構成によって必要です。

購入先と参考価格は、[Configurator](BBLP_BLUES_configurator.html) の「パーツ一覧」タブの「購入先」に、選んだ構成の部品だけをまとめて表示しています。

部品の一覧（購入先・アフィリエイトリンクを含む）は、[parts.csv](https://github.com/kirin-sha/keyboard_public/blob/main/BareBandLP_BLUES/00_Document/parts.csv) でも公開しています。

### ケース

| 部品 | 数量 | `無線` +`Re-Mix` | `有線` +`Re-Mix` | `無線` +`Lo-Fi` | `有線` +`Lo-Fi` | 備考 |
| ----------------------- | --: | -------------- | -------------- | ------------- | ------------- | -------------------------------------------------------------- |
| ボトム | 1 | ○ | ○ | ○ | ○ | Lo-Fi 用と Re-Mix 用がある |
| SW プレート 2mm | 1 | ○ | ○ | ○ | ○ |  |
| SW プレート 3mm | 1 | ○ | ○ |  |  |  |
| パッチプレート 親指用（1.25u×3） | 2 | △ | △ |  |  | 親指キーがパッチ有のとき |
| パッチプレート アローキー用 | 1 | △ | △ |  |  | アローキーがパッチ有のとき |
| デコレーションプレート | 1 | ○ | ○ | ○ | ○ | 任意<br>Lo-Fi 用と Re-Mix 用がある（※2） |
| ラバーバンド | 4 | ○ | ○ | ○ | ○ | 奥は幅 25mm まで、手前は幅 20mm まで |
| ハネナイトテープ（厚さ 3mm・幅 10mm） | 適量 | ○ | ○ | ○ | ○ | 裏面の四隅と中央の 6 か所に貼る<br>Re-Mix は表面の四隅にも |
| ハネナイトテープ（厚さ 1mm・幅 10mm） | 適量 |  |  | ○ | ○ | Lo-Fi で表面の四隅に貼る |

- ※2 エンコーダなしなら、中央の穴のない版（nocircle）も使用できます。
- ハネナイトテープの貼り方は、[[#組み立てる]] を参照してください。
- ケースはご自身で [JLCCNC](https://jlccnc.com/) などに発注できます。記事にまとめる予定です ==作成中==。PCB に接触する SW プレート（重ね順で 2mm か 3mm）は、絶縁性の高い塗装を推奨します。
- ケース・プレートは穴が多く薄い板状のため、多少の歪みがある場合があります。また、粉体塗装では、塗装時に小傷や色むらが出ることがあります。
- オリジナル PCB を設計したなどで SW プレート／デコレーションプレートの穴の形を変えたい場合は、設計者向けの [プレートビルダー](BBLP_BLUES_PlateBuilder.html) で、STEP の穴を加工できます。
	- ビルダーの使用で生じた問題について、責任を負いかねます。

### キースイッチ

MX と Choc V2 の内訳は、[[#1. ケース：Re-Mix / Lo-Fi|1. ケース]] と [[#6. プレートの重ね順：全キー MX / Choc V2 併用|6. プレートの重ね順]] で選んだ内容で変わります。

| 部品 | `無線` +`Re-Mix` | `有線` +`Re-Mix` | `無線` +`Lo-Fi` | `有線` +`Lo-Fi` | 備考 |
| -------------------- | -------------- | -------------- | ------------- | ------------- | ------------------------------------------ |
| キースイッチ（合計） | 66〜69 | 72 | 66〜69 | 72 | 電池の本数で決まる |
| うち MX | 56〜69 | 62〜72 |  |  | パッチ無（Choc V2）の分だけ減る |
| うち Choc V2 | 0〜10 | 0〜10 | 全数 | 全数 | パッチ無（Choc V2）の分 |
| Choc V2 用ホットスワップソケット | Choc V2 と同数 | Choc V2 と同数 | 全数 | 全数 |  |

### キーキャップ

印字にこだわらなければ、おおむね一般的なキーキャップセットでそろえられる構成です。

ただし、1u の Shift や 1.25u の Enter のように、キーキャップセットに必要なサイズが入っていなかったり、入っていても行が合わなかったりすることがあります。購入する前に、下の表で確認してください。

- Choc V2 のステムは MX と同じ十字形なので、Lo-Fi にも MX 用のキーキャップが付きます。ただし、プロファイルによってはスイッチや SW プレートに接触することがあります。==Choc V1 用のキーキャップは付きません==。
	- 参考：[「Acid Caps "Premium"」と各スイッチの干渉をチェックするよ！ - 自作キーボード温泉街の歩き方](https://salicylic-acid3.hatenablog.com/entry/acid-caps-interference-check)／[ChocV2 対応キーキャップ - 遊舎工房](https://shop.yushakobo.jp/collections/keycaps-for-choc-v2)
- Yuzu Keycaps でテンプレートを公開しています。そのテンプレートで作ったキーキャップは、[Configurator](BBLP_BLUES_configurator.html) の「キーキャップ」タブで Yuzu Keycaps からエクスポートした SVG を読み込むと、配色と印字を 3D で確かめられます。
	- [BBLP\_PBS keycaps](https://yuzukeycaps.com/c/f1e1298d-9df3-4947-b390-77da3a278c8c)
	- [BBLP\_PBS\_CVX keycaps](https://yuzukeycaps.com/c/a7f8d639-7416-4647-b8bd-b0ba93061362)
	- [BBLP\_PFF keycaps](https://yuzukeycaps.com/c/687d76fe-9574-470c-a11b-685f36f98944)
	- [BBLP\_PFF\_CVX keycaps](https://yuzukeycaps.com/c/c8c92312-3e01-4d6e-b76b-da8ebdbcfb70)

#### キー数

| サイズ        | 電池なし（72 キー） | 電池 1 本（69 キー） | 電池 2 本（66 キー） | 位置                                         |
| ---------- | ----------: | -----------: | -----------: | ------------------------------------------ |
| 1u         |          60 |           57 |           54 | 文字・数字・記号、上部の左右 3 キー、アローキー、右 Shift、Win |
| 1.25u      |           2 |            2 |            2 | Enter、左 Ctrl                               |
| 1.25u（親指）  |           6 |            6 |            6 | 親指キー。コンベックス（凸）を推奨                          |
| 1.5u       |           2 |            2 |            2 | Tab、BackSpace                              |
| 1.75u      |           2 |            2 |            2 | CapsLock の位置、左 Shift                       |

#### 必要なモディファイキーのサイズ/行

行は、数字の段を 1 行目として数えています。Cherry や OEM のように行ごとに形が違うプロファイルで選ぶときの目安にしてください。

表の「キーの例」は初期キーマップに合わせています。

| サイズ   | 行   | キーの例                                |
| ----- | --- | ----------------------------------- |
| 1.5u  | 2   | Tab                                 |
| 1.5u  | 2   | BackSpace                           |
| 1.75u | 3   | CapsLock（初期キーマップでは半角／全角、長押しで Ctrl） |
| 1.25u | 3   | Enter                               |
| 1.75u | 4   | 左 Shift                             |
| 1u    | 4   | 右 Shift                             |
| 1.25u | 5   | 左 Ctrl                              |
| 1u    | 5   | Win                                 |

- CapsLock の位置には、==ステップなしの 1.75u== を使ってください。ステップ付き（段差のある形）は、ステムが中央にない場合が多く使用できません。

### PCB・電子部品

| 部品 | 数量 | `無線` +`Re-Mix` | `有線` +`Re-Mix` | `無線` +`Lo-Fi` | `有線` +`Lo-Fi` | 備考 |
| ---------------------------------- | --- | -------------- | -------------- | ------------- | ------------- | ------------------------- |
| BMP BOOST | 1 | ○ |  | ○ |  |  |
| Pro Micro 互換ボード（ATmega32U4/RP2040） | 1 |  | ○ |  | ○ | key micro や KB2040 など |
| コンスルー 高さ 2.5mm（13 ピン） | 2 本 | ○ |  | ○ |  |  |
| コンスルー 高さ 2.5mm（12 ピン） | 2 本 |  | ○ |  | ○ |  |
| コンスルー 高さ 6.0mm（計 13 ピン） | 2 列分 | ○ |  | △ |  | 3〜6 ピンを組み合わせて 13 ピンの列を 2 つ作る |
| コンスルー 高さ 6.0mm（計 12 ピン） | 2 列分 |  | ○ |  | △ | 3〜6 ピンを組み合わせて 12 ピンの列を 2 つ作る |
| 単 4 電池 | 1〜2 | ○ |  | ○ |  | アルカリ電池、ニッケル水素充電池（エネループなど） |
| アンダーグロー用 LED（SK6812MINI-E） | 4 |  |  |  |  | 任意 |

スライドスイッチと電池ホルダは無線オプションに入っていますが、エンコーダとノブはどのキット・オプションにも入っていません。ご自身で入手する場合は、[[#はんだ付けが必要]] の型番と、[[#4. エンコーダ：RKJXT1F42001＋ノブ / Ano Rotary Encoder / なし|4. エンコーダ]] のノブの例を参考にしてください。

# 使用する工具

| 工具               | 必要度    | 備考                                             | 参考                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| ---------------- | ------ | ---------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 温度調節できるはんだごて     | **必須** | 温度調節のない安価なこては高温になりすぎ、部品を傷めやすい                  | [Amazon：白光 FX600-02](https://www.amazon.co.jp/dp/B006MQD7M4?th=1&linkCode=ll2&tag=kirinsha05-22&linkId=738d01313e947e48e70c72cf13c5b0cf&ref_=as_li_ss_tl)<br>[Amazon：PINECIL](https://www.amazon.co.jp/PINE64-PINECIL-%E3%82%B9%E3%83%9E%E3%83%BC%E3%83%88%E3%83%9F%E3%83%8B%E3%83%9D%E3%83%BC%E3%82%BF%E3%83%96%E3%83%AB%E3%81%AF%E3%82%93%E3%81%A0%E3%81%94%E3%81%A6/dp/B096X6SG13?__mk_ja_JP=%E3%82%AB%E3%82%BF%E3%82%AB%E3%83%8A&crid=13EK1OSLK7R41&dib=eyJ2IjoiMSJ9.LBc5yq512NqGMLNXVKNoBG1g3dmSQMumTFf8Iy9eJvQWqz0bSYUF4VLXslsRN34BpOYIW-TpRaoUZwiR62n1UehpsajRlKEYmGhY4MZ7qjpFq37ZNf7tD5vNpIEbsKA3dO9flGKyLT0Wpi-K_-Zke30s5QbCidNJpKMwEEdz6FWa7FMVGnifFSraz_mMYumhpNTQ46oNFiTH17FB0C-6oObZL8sgGwkDJVSo-_6lwy-4D8mZzSA2KAXYdgW_iCkW2UxbGZifMMwI78zIq7vSoybs9TqBro5hDwunka_vQXw.awSU14DuthdFWEx1QEMtibXi-qHNN_-_G6yYFbfdjyU&dib_tag=se&keywords=PINECIL&qid=1794451758&sprefix=%E5%8D%8A%E7%94%B0%E3%81%93%E3%81%A6type-c%2Caps%2C299&sr=8-1&ascsubtag=srctok-09a69514dad8636e&btn_type=ss&btn_ref=srctok-09a69514dad8636e&linkCode=ll2&tag=kirinsha05-22&linkId=5c51553bcd82ee8717ec2f532ca6cf4f&ref_=as_li_ss_tl)                                                                                                                                                                                                                         |
| はんだこて台           | **必須** |                                                | [Amazon：YIHUA X-4 はんだこて台](https://www.amazon.co.jp/dp/B0B4CP7MX7?ascsubtag=srctok-5cb1656765c1f6fd&btn_type=ss&btn_ref=srctok-5cb1656765c1f6fd&linkCode=ll2&tag=kirinsha05-22&linkId=ba8e0cade2ed91181920d71913395794&ref_=as_li_ss_tl)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| はんだ              | **必須** | 太さ 0.8〜1mm 程度                                  | [Amazon：goot SD-82（鉛入り）](https://www.amazon.co.jp/dp/B0C8YXTY9T?ascsubtag=srctok-154d8b49078660d4&btn_type=ss&btn_ref=srctok-154d8b49078660d4&th=1&linkCode=ll2&tag=kirinsha05-22&linkId=a40314371457fcb2846a3c1007ed4672&ref_=as_li_ss_tl)<br>[Amazon：goot SD-72（鉛フリー）](https://www.amazon.co.jp/dp/B0C8YXGS8F?ascsubtag=srctok-0a41e7542d724f37&btn_type=ss&btn_ref=srctok-0a41e7542d724f37&th=1&linkCode=ll2&tag=kirinsha05-22&linkId=53702cb5f91e7107113cf3ffb22b1cf0&ref_=as_li_ss_tl)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ニッパー             | **必須** | 電池ホルダのピンを短くするのに使用                             | [Amazon：ENGINEER NS-04](https://www.amazon.co.jp/dp/B000TGJSWG?ascsubtag=srctok-0dda3037167d6119&btn_type=ss&btn_ref=srctok-0dda3037167d6119&th=1&linkCode=ll2&tag=kirinsha05-22&linkId=b8940f4cf46fd3f5019a30b2588a0496&ref_=as_li_ss_tl)<br>[Amazon：ツノダ つかめるニッパー TH-125CNC](https://www.amazon.co.jp/dp/B08VWG2FQH?ascsubtag=srctok-6efe1ff057a84842&btn_type=ss&btn_ref=srctok-6efe1ff057a84842&th=1&linkCode=ll2&tag=kirinsha05-22&linkId=389171be32416cd9f2fea36abba02dec&ref_=as_li_ss_tl)<br>                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
| ピンセット            | **必須** | パーツの保持のほか、ファームウェア書き込み時に RST と GND をショートさせるのに使用 | [Amazon：goot TS-15](https://www.amazon.co.jp/%E5%A4%AA%E6%B4%8B%E9%9B%BB%E6%A9%9F%E7%94%A3%E6%A5%AD-goot-TS-15-%E7%B2%BE%E5%AF%86%E3%83%94%E3%83%B3%E3%82%BB%E3%83%83%E3%83%88/dp/B0036RN5CE?__mk_ja_JP=%E3%82%AB%E3%82%BF%E3%82%AB%E3%83%8A&crid=375K8TH1VW7VS&dib=eyJ2IjoiMSJ9.TA3Y8dxeu19nMr-alpjqYU1lBEKBKTsh8CrHcDTm3Fq4FBn3KBFvWP1HuIKKL9JpD7ZG0b-oDJ77byj7jmZCCEGm6xzSmzdgi-sL87vlVyH3jDvhopCs1E8eJ4B0DXF5f5n1-LM8d70bruAWjFbaejBVGzQmWQq_y8GiJMcQfsCgNwltGpmrURviNLdPqNMC-lTzMUQ99anAcfPqSYlKU3duhcpJXSOWtRh6Kyje6s0yg1HOzQfpI3NU3jm5yNQHTyimfcYdBkUrg-J_TLfndOUktHQoP-ujQJquDuUstNE.nUAYDOhT0tXvteRw94AvjYzUpZJ21PKE392Vt-unfzs&dib_tag=se&keywords=%E3%83%94%E3%83%B3%E3%82%BB%E3%83%83%E3%83%88%2B%E7%B2%BE%E5%AF%86%E9%9B%BB%E6%B0%97%E9%80%9A%E3%81%99&qid=1794453943&sprefix=%E3%83%94%E3%83%B3%E3%82%BB%E3%83%83%E3%83%88%2B%E7%B2%BE%E5%AF%86%2B%E3%81%A7%E3%82%93%E3%81%8Dt%2Caps%2C1079&sr=8-8&th=1&ascsubtag=srctok-417b5b597209c45f&btn_type=ss&btn_ref=srctok-417b5b597209c45f&linkCode=ll2&tag=kirinsha05-22&linkId=03162728eb968ff82028613be0dcf3ca&ref_=as_li_ss_tl)                                                                                                                                                                                                                                                                                      |
| キーキャップ外し         | **必須** | キーキャップセットを購入すると付属することも多い                       | [Amazon：MEDUSHASHA キートップ引抜工具](https://www.amazon.co.jp/MEDUSHASHA-%E3%82%AD%E3%83%BC%E3%83%88%E3%83%83%E3%83%97%E5%BC%95%E6%8A%9C%E5%B7%A5%E5%85%B7-%E3%83%A1%E3%82%AB%E3%83%8B%E3%82%AB%E3%83%AB%E3%82%AD%E3%83%BC%E3%83%9C%E3%83%BC%E3%83%89-%E3%82%AD%E3%83%BC%E3%82%AD%E3%83%A3%E3%83%83%E3%83%97%EF%BC%86%E3%82%AD%E3%83%BC%E3%82%B9%E3%82%A4%E3%83%83%E3%83%81-%E3%82%AD%E3%83%BC%E3%83%9C%E3%83%BC%E3%83%89%E3%83%A1%E3%83%B3%E3%83%86%E3%83%8A%E3%83%B3%E3%82%B9%E7%94%A8%E5%B7%A5%E5%85%B7/dp/B0BWMNCFJ7?__mk_ja_JP=%E3%82%AB%E3%82%BF%E3%82%AB%E3%83%8A&crid=1KJT5FV6YTNTS&dib=eyJ2IjoiMSJ9.07LvPlyPE7ao6OoyDiSs6gv2QgXVrh87SIpdetPp4c_5t-gZKy5CT5PLdilDthcrmddenSh2UowpaqhHvpM3Op4ctq-6eVqcr_cLqPJ_lUSIxH0nHNF-I8adNgnehoLoPzYofVAfe7o6MAWXK2JbLeIPERyK1-ZYJEeE46VrVlICz_2SGhz3sacBcKaaOV-hQ7jehITMEwLKTJcVuLoWfOYkxk1ZinME8YFp4x3lXgHlVW61RzYAw1_00UhOhh-YN3zTbgQjoA-Je_3pZe4SZNcnlbLUo378OP8cyz7Rz4E.bJfpabYgv8skqW4MwjJsNh3gLJewnZwkMUiFdcistTI&dib_tag=se&keywords=%E3%82%AD%E3%83%BC%E3%82%AD%E3%83%A3%E3%83%83%E3%83%97%E5%A4%96%E3%81%97&qid=1794454003&sprefix=%E3%82%AD%E3%83%BC%E3%82%AD%E3%83%A3%E3%83%83%E3%83%97%E5%A4%96%E3%81%97%2Caps%2C269&sr=8-7&ascsubtag=srctok-002d8645d9d7c135&btn_type=ss&btn_ref=srctok-002d8645d9d7c135&linkCode=ll2&tag=kirinsha05-22&linkId=e2b57c7b2dfe37b2126cfb0abba48f80&ref_=as_li_ss_tl) |
| カプトンテープ・マスキングテープ | **必須** | 部品の仮止めに使用                                      | [Amazon：TERAOKA カプトンテープ 650S](https://www.amazon.co.jp/dp/B07PP8946V?_encoding=UTF8&th=1&ascsubtag=srctok-3e214b74be61aa99&btn_type=ss&btn_ref=srctok-3e214b74be61aa99&linkCode=ll2&tag=kirinsha05-22&linkId=bf5053ccc729a556a10460e8a1ea346c&ref_=as_li_ss_tl)<br>[Amazon：TRUSCO ポリイミドテープ TPFT-10-33](https://www.amazon.co.jp/%E3%83%88%E3%83%A9%E3%82%B9%E3%82%B3%E4%B8%AD%E5%B1%B1-TRUSCO-%E3%83%9D%E3%83%AA%E3%82%A4%E3%83%9F%E3%83%89%E7%B2%98%E7%9D%80%E3%83%86%E3%83%BC%E3%83%97-10mmx33m-TPFT-10-33/dp/B083XG3FCJ?__mk_ja_JP=%E3%82%AB%E3%82%BF%E3%82%AB%E3%83%8A&crid=2T1DTDWKRGWKO&dib=eyJ2IjoiMSJ9.MnUGoEvzqBXLRvKldFUkzzDcoldx_DFh-EPcgOwMhgmfXlRVA4nHRhVS9lbSlPa9OVDDufVIRDoeECF6mazezbL2zf7zilCh8GJI8NfSJWs3VLEJGG284zTK1NKVuz9Uu6yrYgweXbFUZ5UgC6qnCbzBZR5Dy7SS4NXwAIOlLFvEq6DyVOEymXjmY6rsPPJXaas38u-Nxh3KD9SVcf-8HSEMsyJzPTx0r4voA8U8GdDYAWDn7ERiygTVv8eEmK4_rR3WAtXRJv6c7GYw7uwGo7bmX04-p6pXSYPnkZ2gncY.qNaf4ybRaxYGTYp-X4g4R41pYBhi-822qIoqWFRqsRU&dib_tag=se&keywords=%E3%82%AB%E3%83%97%E3%83%88%E3%83%B3%E3%83%86%E3%83%BC%E3%83%97&qid=1795354951&s=industrial&sprefix=%E3%82%AB%E3%83%97%E3%83%88%E3%83%B3%E7%B2%98%E3%83%86%E3%83%BC%E3%83%97%2Cindustrial%2C214&sr=1-6&th=1&linkCode=ll2&tag=kirinsha05-22&linkId=185065d4e22738c03777993504922c58&ref_=as_li_ss_tl)                     |
| スイッチ抜き工具         | あると便利  | このキーボードではスイッチが抜けやすいので、不要かも                     | [Amazon：キーキャップ・スイッチ両用の引抜工具](https://www.amazon.co.jp/%E3%83%A1%E3%82%AB%E3%83%8B%E3%82%AB%E3%83%AB%E3%82%AD%E3%83%BC%E3%83%9C%E3%83%BC%E3%83%89-%E3%82%AD%E3%83%BC%E3%83%88%E3%83%83%E3%83%97%E5%BC%95%E6%8A%9C%E5%B7%A5%E5%85%B7-%E3%82%AD%E3%83%BC%E3%82%AD%E3%83%A3%E3%83%83%E3%83%97%EF%BC%86%E3%82%AD%E3%83%BC%E3%82%B9%E3%82%A4%E3%83%83%E3%83%81-%E3%82%AD%E3%83%BC%E3%83%9C%E3%83%BC%E3%83%89%E3%83%A1%E3%83%B3%E3%83%86%E3%83%8A%E3%83%B3%E3%82%B9%E7%94%A8%E5%B7%A5%E5%85%B7-%E5%BC%95%E3%81%8D%E6%8A%9C%E3%81%91%E3%82%8B%E3%82%AD%E3%83%BC/dp/B07SDQ2ZGN?dib=eyJ2IjoiMSJ9.kulRr5lrHZmKdLxbE9ehNL40nuSqJMakYG-Q99o5xPvtYBGcf8KXtPbf-JtRXp1ZF8FrHtQ2f6F40rPCK0x018Lb1DFwbJnHBa2caRPJZ8zKP4BqhJINkhoxfzU6yRveIs6G76osglx7mJxm1Hu4mtIY6XNt1ECEE7jgx0crqhJ_LUgbrZsLkqg2Nd1ewqnPaP3htGxJJJAMh9kgj7ukJs5ay0Ju7lj4P84jjTCEWKww1HG4l6myRpb0Mk5kfGqa8ihSNGoNuW_6J6Y9VLyfzey29tKDkNZJk5B12VUmvGA.jrLLCc9HY3rODqBgJM6FNBHUecIkil91ue5zApUhBbU&dib_tag=se&keywords=%E3%82%B9%E3%82%A4%E3%83%83%E3%83%81%E6%8A%9C%E3%81%8D%E5%B7%A5%E5%85%B7&qid=1794454348&sr=8-8&ascsubtag=srctok-68d546b31c11abf1&btn_type=ss&btn_ref=srctok-68d546b31c11abf1&linkCode=ll2&tag=kirinsha05-22&linkId=4e2138bdcb716877c2b14bbce79de4c6&ref_=as_li_ss_tl)                                                                                               |
| フラックス            | あると便利  |                                                | [Amazon：HOZAN H-722-P](https://www.amazon.co.jp/%E3%83%9B%E3%83%BC%E3%82%B6%E3%83%B3-HOZAN-%E3%83%9A%E3%83%B3%E3%82%BF%E3%82%A4%E3%83%97%E3%81%A7%E5%A1%97%E3%82%8A%E3%82%84%E3%81%99%E3%81%84%E3%83%95%E3%83%A9%E3%83%83%E3%82%AF%E3%82%B9-%E5%B0%8F%E3%81%95%E3%81%84%E7%AF%84%E5%9B%B2%E3%81%AB%E4%BD%BF%E3%81%84%E3%82%84%E3%81%99%E3%81%84%E3%83%9A%E3%83%B3%E5%9E%8B%E5%AE%B9%E5%99%A8-H-722-P/dp/B07QGXT74X?__mk_ja_JP=%E3%82%AB%E3%82%BF%E3%82%AB%E3%83%8A&crid=256MG6NVT6BYE&dib=eyJ2IjoiMSJ9.Q6ZcdTkLcPBu1yOVDVvS_UF3dn55BwsK9pzKnq8i8H0YUah8jVUiIXo1__huI0DCewBT9bZMfF_c1mL8U5U9b4SbzH9M1jmdZuKx0riQaqe8jQWkOM4E8onLVfIz7Z4cdhxoKtMihvk39B-C1FMf_S8tuqtUgqAdR7ugeNCXLOEbWcM0OEOLGjc-eo_RBDR9M10MAQETvetpgjQx6szwov8yJQTe3e6PPrgMXXebRLFOSggBgn_W2fq88-_WGSsXh606EZyZzYGYnahLvB6GxzMCNkdViTt6zVIgkEKB6ds.LywqsrjMEtrtIFdhJFo9tUhQQgoQIzo7V24LkTGIA28&dib_tag=se&keywords=%E3%83%95%E3%83%A9%E3%83%83%E3%82%AF%E3%82%B9&qid=1794454409&sprefix=%E3%83%95%E3%83%A9%E3%83%83%E3%82%AFs%2Caps%2C396&sr=8-6&th=1&ascsubtag=srctok-0a94937b8b268bd0&btn_type=ss&btn_ref=srctok-0a94937b8b268bd0&linkCode=ll2&tag=kirinsha05-22&linkId=17cd934dfe947d378fa0a0081666466d&ref_=as_li_ss_tl)                                                                                                                                   |
| はんだシュッ太郎         | あると便利  | 電池ホルダやエンコーダ類を変更したくなったときに使用                    | [Amazon：サンハヤト はんだシュッ太郎 NEO HSK-300](https://www.amazon.co.jp/%E3%82%B5%E3%83%B3%E3%83%8F%E3%83%A4%E3%83%88-HSK-300-%E3%81%AF%E3%82%93%E3%81%A0%E3%82%B7%E3%83%A5%E3%83%83%E5%A4%AA%E9%83%8ENEO-45W%E3%82%BF%E3%82%A4%E3%83%97/dp/B01FEV2BPG?ascsubtag=srctok-12b2b8c9ee080055&btn_type=ss&btn_ref=srctok-12b2b8c9ee080055&linkCode=ll2&tag=kirinsha05-22&linkId=5e557416c5d47c281f6f1213a0927edf&ref_=as_li_ss_tl)<br>[楽天：サンハヤト はんだシュッ太郎 NEO HSK-300](https://hb.afl.rakuten.co.jp/ichiba/12e25e26.080c3f31.12e25e27.56ecea42/?pc=https%3A%2F%2Fproduct.rakuten.co.jp%2Fproduct%2F-%2F666287496a43955f968e533c80a34100%2F&link_type=hybrid_url&ut=eyJwYWdlIjoiaXRlbSIsInR5cGUiOiJoeWJyaWRfdXJsIiwic2l6ZSI6IjI0MHgyNDAiLCJuYW0iOjEsIm5hbXAiOiJyaWdodCIsImNvbSI6MSwiY29tcCI6ImRvd24iLCJwcmljZSI6MSwiYm9yIjoxLCJjb2wiOjEsImJidG4iOjEsInByb2QiOjEsImFtcCI6ZmFsc2V9)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| テスタ             | あると便利  | 導通モードがあれば十分                                    | [Amazon：OHM TST-KJ830B](https://www.amazon.co.jp/dp/B0GWCWMVY7?th=1&ascsubtag=srctok-730282f7fe9455cc&btn_type=ss&btn_ref=srctok-730282f7fe9455cc&linkCode=ll2&tag=kirinsha05-22&linkId=a399f85cb1d3af195e0ad74d8a54380f&ref_=as_li_ss_tl)                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |

# はんだ付けの有無

PCB の裏面に載る部品は、一部を除き JLCPCB で実装済みです。

## はんだ付け不要（PCB に実装済み）

| 部品          | 値     | 型番                |  個数 | 役割                          |
| ----------- | ----- | ----------------- | --: | --------------------------- |
| ダイオード       |       | 1N4148W           |  77 | キーマトリクスの逆流防止                |
| ショットキーダイオード |       | B5819W            |   2 | 電池ごとの逆流防止                   |
| ホットスワップソケット | MX 用  | CPG151101S11-16   |  72 | MX スイッチの差し込み口               |
| コンデンサ       | 10µF  | CL21A106KAYNNNE   |   2 | 電源の平滑                       |
| コンデンサ       | 0.1µF | CC0805KRX7R9BB104 |   5 | アンダーグロー LED とレベル変換 IC のパスコン |
| 抵抗          | 330Ω  | 0805W8F3300T5E    |   1 | インジケータ LED の電流制限            |
| 抵抗          | 330Ω  | 0805W8F3300T5E    |   1 | アンダーグロー LED の信号線の直列抵抗       |
| レベル変換 IC    |       | 74AHCT1G125       |   1 | アンダーグロー LED の信号を 5V に変換     |
| LED         | 朱色    | SML811UTT86A      |   1 | インジケータ                      |

## はんだ付けが必要

### 無線接続

| 部品         | 型番                |  個数 | 役割           |
| ---------- | ----------------- | --: | ------------ |
| スライドスイッチ   | SS-12SDP2 互換品     |   1 | 電池の電源を入れ切りする |
| 単 4 電池ホルダ | Keystone 2466 互換品 | 1〜2 | 単 4 電池を載せる   |

### 有線接続のみ

| 部品              | 型番                   |  個数 | 役割                                           |
| --------------- | -------------------- | --: | -------------------------------------------- |
| Pro Micro 互換ボード | key micro／KB2040 など |   1 | キーボードの頭脳。コンスルー対応でないボードは、マイコン側にコンスルーのはんだ付けが必要 |
| （オプション）スライドスイッチ | SS-12SDP2 互換品        |   1 | ケースにスイッチ用の穴が開いたままになるので、気になる方は実装してください        |

### オプション

| 部品                   | 型番                                |          個数 | 役割                           |
| -------------------- | --------------------------------- | ----------: | ---------------------------- |
| 4 方向スイッチ付きのエンコーダ       | RKJXT1F42001（ALPS）                |           1 | Re-Mix 用（Lo-Fi も可） |
| 4 方向スイッチ付きのエンコーダ       | [Ano Rotary Encoder](https://www.adafruit.com/product/5001)（Adafruit 5001） |           1 | Lo-Fi 用                      |
| Choc V2 用ホットスワップソケット |                                   | Choc V2 と同数 | Choc V2 スイッチの差し込み口           |
| フルカラー LED            | SK6812MINI-E                      |           4 | アンダーグロー用<br>有線接続のときだけ光る      |

# 作業を始める前に

- はんだ付けと部品の抜き差しは、==USB と電池の両方を外した状態==で行います。
- 無線接続は乾電池 1 本から動作します。2 本載せる場合は、PCB の極性表示に合わせます。2 本とも同じ向きになります。
- スイッチをソケットに差すときは、==ソケットの裏側を支えながら==まっすぐ入れます。支えずに強く押すと、実装済みのソケットが PCB から剥がれてしまうことがあります。
- スイッチを差す前に、ピンが曲がっていないか確認します。曲がったまま押し込むと、ソケットを傷めます。
- 写真と手元の部品が異なる場合は、PCB のシルク印字と同梱の案内を優先してください。

## はんだ付けの目安

- はんだごての温度は、鉛入りのはんだなら 280℃ 前後、鉛フリーはんだなら 320〜350℃ 程度が目安です。
- こて先を端子とパッドの両方に当てて 1〜2 秒温め、そこへはんだを送ります。
- はんだが端子の根元まで広がり、山のような形になれば十分です。球になって乗っているだけのときは、温めが足りていないのでもう少しこてを当ててください。
- はんだ付けが初めての方や久しぶりの方は、ブラウザゲームの [自作キーボードビルダー](https://takashi.company/kbdsim/) で感覚をつかんでおくとよいと思います。組み立ての手順はキーボードごとに違いますが、はんだ付けのやり方はどのキーボードでも共通です。

# 組み立て手順

- ★ が付いている STEP は選択制です。構成に合わないものは飛ばしてください。
- 基本的に、背が低く平たい部品から順に取り付けます。高い部品を先に付けると、PCB を裏返したときに安定せず、はんだ付けしにくくなるためです。
- 事前に実装されているパーツはすべて裏面なので、自分ではんだ付けする部品も、裏面→表面の順に付けると作業しやすくなります。

> [!photo] 取り付ける順番
> ![取り付ける順番](attachment/assembly_order.png)

## STEP 1 PCBA 済みの PCB を確認する

1. 裏面をよく見て、ソケット、ダイオード、LED に欠けや浮きがないか確認します。
2. 気になる箇所があれば、自分で付け直す前に、まずは写真に撮って、[[#問い合わせ先]] までご連絡ください。

> [!photo] PCBA 済みの PCB の表と裏
> ![PCB 表面](attachment/pcb_front.jpg)
> ![PCB 裏面](attachment/pcb_back.jpg)
> 画像：BareBandLP BLUES Configurator の 3D 表示

## STEP 2 ★Choc V2 用のソケットを取り付ける

`Choc V2 スイッチを使う場合のみ` PCB の裏面に取り付けます。

1. PCB の裏面で、Choc V2 用のソケットを載せるパッドの片方に予備はんだします。
2. その上にソケットを載せます。向きに注意します。ソケットの角ばっている方を、`┐` に合わせます。
3. パーツとパッドを温め、はんだ付けします。
4. 浮きがないか確認し、もう片方もはんだ付けしていきます。

> [!photo] Choc V2 用ソケットの向き
> ![Choc V2 用ソケットの位置](attachment/choc_socket.jpg)
> 画像：BareBandLP BLUES Configurator の 3D 表示

## STEP 3 ★アンダーグロー用 LED を取り付ける

`アンダーグローを使う場合のみ` PCB の裏面に取り付けます。

1. PCB の裏面で、LED 用パッドのどれか 1 つに予備はんだします。4 個の LED すべてで同じように予備はんだします。
2. 計 4 個の LED をそれぞれの場所に載せます。LED には、角が欠けた端子が 1 つあります。LED の発光面が自分を向くようにし、角が欠けた端子を四角いシルクに合わせます。
3. パーツとパッドを温め、はんだ付けします。
4. 予備はんだした端子のはんだ付けが終わったら、その LED の残り 3 つの端子もはんだ付けします。
5. 手順 3〜4 を、4 個の LED すべてで繰り返します。

> [!photo] LED の向き
> ![アンダーグロー LED の位置](attachment/led_orientation.jpg)
> 画像：BareBandLP BLUES Configurator の 3D 表示

## STEP 4 ★スライドスイッチを取り付ける

`無線接続の場合のみ` スライドスイッチ（SS-12SDP2）を表面に取り付けます。

1. スライドスイッチを、PCB 表面の所定の位置に差し、カプトンテープで仮止めします。
2. 浮きがないことを確認し、裏からピンを 1 本はんだ付けします。
3. 位置を確認し、残りのピンをはんだ付けします。

> [!photo] スライドスイッチの位置
> ![スライドスイッチ](attachment/slide_switch.jpg)
> 画像：BareBandLP BLUES Configurator の 3D 表示

## STEP 5 ★電池ホルダを取り付ける

`無線接続の場合のみ` 単 4 電池ホルダを左右のどちらか、または両方に取り付けます。

> [!photo] 電池ホルダと重なる 6 キーの位置
> ![電池ホルダと重なる 6 キー](attachment/battery_6keys.jpg)
> 画像：BareBandLP BLUES Configurator の 3D 表示

1. PCB の表面を出します。
2. PCB の極性表示を確認し、ホルダの向きを合わせて差します。電池はまだ入れません。
3. カプトンテープで仮止めします。
4. PCB をひっくり返し、飛び出しているピンを根元ぎりぎりで切り取ります。長いままだとボトムに当たるためです。
	- ニッパーでカットする際、==ピンが飛んでいくことがあります==。危険なので [つかめるニッパー](https://link.amazon/B02UxOlfQ) や [保護メガネ](https://link.amazon/B07BOC4Fi) などで対策してください。
		- マスキングテープなどで 2 本のピンをつないでからカットすると、通常のニッパーでも飛びにくくなります。
5. ホルダが傾いたり浮いたりしていないか確認します。
6. 2 つのピンをそれぞれはんだ付けします。
7. プラスとマイナスの向きが PCB 表示どおりになっているか確認します。PCB の表面（BareBandLP の文字がある面）を上にしたとき、==右側がマイナス==になっていれば問題ありません。

> [!photo] ピンを切る前と切った後
> ![電池ホルダのピンを切る前|340](attachment/dd1ebfaa8efdafeb7ece6b1da5d5c77e_MD5.jpeg)
> ![電池ホルダのピンを切った後|340](attachment/def7d34f59dff55d684de1209701edc1_MD5.jpeg)

> [!photo] 電池ホルダの取り付け位置と極性表示
> ![電池ホルダ](attachment/battery_holder.jpg)
> 画像：BareBandLP BLUES Configurator の 3D 表示

## STEP 6 ★エンコーダを取り付ける

`エンコーダを使う場合のみ` ケースに合わせて、どちらかを表面に取り付けます。

### RKJXT1F42001（Re-Mix。Lo-Fi も可）

- RKJXT1F42001 を採用する場合、中央ボタン（センタープッシュ）は==キーマップで無効==にしてください。RKJXT1F42001 は、上下左右に倒したときに一緒に中央も押される構造になっているためです。

1. RKJXT1F42001 を表面中央のエンコーダの位置に差し、浮きがないようにテープで仮止めします。
2. 裏からピンを 1 本だけはんだ付けします。
3. 浮きがないか確認し、残りのピンをはんだ付けします。
4. ノブを取り付けます。

> [!photo] RKJXT1F42001 の取り付け例
> ![RKJXT1F42001＋ノブ](attachment/encoder_rkjxt.jpg)
> 画像：BareBandLP BLUES Configurator の 3D 表示

### Ano Rotary Encoder（Lo-Fi）

1. Ano Rotary Encoder を表面中央のエンコーダの位置に差し、浮きがないようにテープで仮止めします。
2. 裏からピンを 1 本だけはんだ付けします。
3. 浮きがないか確認し、残りのピンをはんだ付けします。

> [!photo] Ano Rotary Encoder の取り付け例
> ![Ano Rotary Encoder](attachment/encoder_ano.jpg)
> 画像：BareBandLP BLUES Configurator の 3D 表示

## STEP 7 マイコンを取り付ける

> [!photo] 部品面を上にする。左が Pro Micro 互換ボード、右が BMP BOOST
> ![Pro Micro 互換ボードと BMP BOOST|420](attachment/819c748852fa33abd191c434b7a72f4b_MD5.jpeg)

- BMP BOOST（無線）：==13 ピン==のコンスルーを PCB のマイコンの位置に差し込みます。はんだ付けは不要です。
- Pro Micro 互換ボード（有線）：==12 ピン==のコンスルーを PCB のマイコンの位置に差し込みます。PCB 外形に近い 2 つのピン（BAT と、その向かいの GND）は==空けておきます==。
	- コンスルーはマイコンボード側にはんだ付けが必要な場合があります。ボード側の仕様をご確認ください。
- コンスルーの高さは 2.5mm か 6.0mm です。選び方とそろえ方は [[#5. マイコンの取り付け：コンスルー 2.5mm / コンスルー 6.0mm|5. マイコンの取り付け]] を参照してください。

> [!photo] 有線で空ける BAT と GND の穴
> ![有線版で空ける穴](attachment/mcu_bat_gnd.jpg)
> 画像：BareBandLP BLUES Configurator の 3D 表示

### コンスルーの差し方

- コンスルーには向きがあります。向きを間違えると、ピンが外れやすくなります。
- 側面の穴（窓）が上寄り（マイコン側）になり、2 本とも窓が同じ方向を向くように差します。

> [!photo] コンスルーの向き
> ![コンスルーの向き](attachment/conthrough_side.png)

1. コンスルー 2 本を、上の向きで PCB のマイコンの穴に重ねます。
2. マイコンボードを、部品面を上にしてコンスルーに載せ、奥まで差し込みます。
3. マイコンボードと PCB にしっかり差し込まれたことを確認します。
4. はんだ付けが必要なマイコンの場合はマイコンの上から、コンスルーのピンを 1 本ずつはんだ付けします。==PCB 側にははんだ付けしない==でください。
5. 複数のピンが同じはんだでくっついていないか（ブリッジしていないか）確認します。

> [!photo] コンスルーを差したマイコンと、PCB に取り付けた状態
> ![マイコンに差したコンスルー|340](attachment/881efb29f3fa16af1c5ad0fffd717d8a_MD5.jpeg)
> ![PCB に取り付けたマイコン|340](attachment/6de951337485fb1c5945c12494ab1ede_MD5.jpeg)

> [!note] マイコンの外し方
> 引っ張らず、PCB の裏に突き出たピンの先を押し出すようにして外します。
> マイコンは静電気に弱いので、触る前に金属に触れるなどして体の静電気を逃がしておきます。
> コンスルーのデータシートでは、同じ穴への抜き差しは 50 回までが目安とされています。あまり頻繁に抜き差ししないようにしましょう。

# 通電前のチェック

通電する前に、下のチェックリストの項目をすべて確認します。

- [ ] 隣り合うパッドの間にはんだがつながっていない
- [ ] PCB にはんだくずや金属片が残っていない
- [ ] 電池ホルダ、スライドスイッチ、エンコーダに浮きやぐらつきがない
- [ ] マイコンの向きが正しく、奥まで差さっている
- [ ] 電池を 2 本入れて試す場合、2 本の向きが同じで、PCB の極性表示と一致している

> [!note] 初めての通電
> 初回は電池を入れず、USB だけで通電します。
> 発熱や異臭があった場合はすぐに USB を外し、原因がわかるまで再通電しないでください。

# ファームウェアの書き込み

書き込むファイルと書き込み方は、マイコンによって異なります。

> [!photo] マイコンごとのファームウェアと書き込み方
> ![マイコンごとのファームウェアと書き込み方](attachment/firmware_map.png)

## ファームウェアの設定

配布しているファームウェアは、BMP BOOST の QMK 版と ZMK 版、Pro Micro 互換ボードの ATmega32U4 版と RP2040 版の 4 種類です。

### 共通

- NKRO は無効です。同時に認識するのは 6 キーと修飾キーまでです。
- キーマップ変更ツールのロック解除の操作は不要です。最初から Vial と ZMK Studio を使用できます。
- 初期キーマップの基本の配列（レイヤ 0）は同じです。

### バージョンごとの違い

|          | BMP BOOST<br>QMK 版 | BMP BOOST<br>ZMK 版 | Pro Micro 互換<br>ATmega32U4               | Pro Micro 互換<br>RP2040 |
| -------- | ------------------ | ------------------ | ---------------------------------------- | ---------------------- |
| キーマップの変更 | Vial               | ZMK Studio         | Vial                                     | Vial                   |
| レイヤの数   | 8                  | 8                  | 3                                        | 4                      |
| 無効にした機能  | NKRO               | NKRO               | 複数あり（[[#有線のマイコン：ATmega32U4 / RP2040]]） | NKRO                   |

## BMP BOOST（無線）

### QMK 版と ZMK 版の違い

BMP BOOST には、QMK 版と ZMK 版の 2 種類のファームウェアを用意しています。どちらか一方を選んで書き込みます。

|            | QMK 版                                              | ZMK 版                                          |
| ---------- | -------------------------------------------------- | ---------------------------------------------- |
| 書き込むファイル   | config.bin                                         | uf2 ファイル                                       |
| 書き込み方      | ストレージにコピー、または BLE Micro Pro Web Configurator で書き込む | ブートローダーモードで現れるドライブにコピー                         |
| 配布と違う設定にする | bmp-vial-config-generator で config.bin を作る         | 設定ファイルを書き換えてビルドし直す（[[#配布と違う設定にしたいとき（ビルドし直し）]]） |
| キーマップの変更   | Vial                                               | ZMK Studio                                     |
| 電池残量（%）の表示 | LiPo バッテリー基準の計算のため、アルカリ電池では新品でも 23〜25% くらいと表示される   | 使う電池に合ったファームウェアを使用すると自動計算される                   |
| スリープ       | 電池で動いているとき、操作しないまま 10 分経つと Deep Sleep              | 電池で動いているとき、操作しないまま 15 分経つと スリープ（Deep Sleep）    |
| スリープからの復帰  | どれかのキーを押す                                          | 左側のキーかアローキーを押す                                 |
| インジケータ LED | 接続状態と電池残量を表示                                       | 接続状態と電池残量を表示                                   |

### 書き込み手順：QMK 版

> [!photo] BMP BOOST・QMK 版の書き込みの流れ
> ![BMP BOOST・QMK 版の書き込みの流れ](attachment/fw_flow_bmp_qmk.png)

- 使うファイル：配布の `config.bin`
- 書き込みツール：[BLE Micro Pro Web Configurator](https://sekigon-gonnoc.github.io/BLE-Micro-Pro-WebConfigurator/)（Google Chrome で開きます）
- 画面つきの解説：[自作キーボードキットを無線化する](https://sekigon-gonnoc.github.io/BLE-Micro-Pro/#/getting_started)、[設定について](https://sekigon-gonnoc.github.io/BLE-Micro-Pro/#/about_config_files)（BLE Micro Pro のドキュメント）

1. BLE Micro Pro Web Configurator で、BMP BOOST のブートローダとアプリケーションを最新版にアップデートします。
	- キーボードの選択では `ble_micro_pro` を選びます。
	- ブートローダを書き込んだら、==USB ケーブルを一度抜き差し==してから、アプリケーション（`ble_micro_pro_vial_x_y_z`）を書き込みます。
2. 配布の config.bin を、次のどちらかの方法で書き込みます。
	- **方法 A：BLE Micro Pro Web Configurator で書き込む**
		1. 「Edit config」のキーボードの一覧で「upload your own」を選びます。
		2. 「Update」を押し、出てきたファイル選択の画面で配布の config.bin を選びます。
		3. USB デバイスを選ぶ画面で BMP BOOST を選び、「接続」を押すと書き込みが始まります。
	- **方法 B：ストレージにコピーする**
		1. USB で PC につなぎます。BMP BOOST がストレージとして認識され、中に CONFIG.BIN が見えます。
		2. 配布の config.bin を、そのストレージにドラッグ＆ドロップします（ファイル名はそのままで構いません）。
3. USB を抜き差しして電源を入れ直し、キーボードとして認識されキーが入力されることを確かめます。

#### 配布と違う設定にしたいとき（bmp-vial-config-generator）

1. 「Append BMP custom keycodes」をクリックして Bluetooth 関連のカスタムキーコードを追加します。
2. 生成した config.json の末尾近くにある `reserved[1]` を `14` に、`reserved[2]` を `1` にします。これらの値は生成のたびに手で直す必要があります。
	- `reserved[1]` は、インジケータ LED の設定です。14 を指定します。
	- `reserved[2]` は、オートスリープの設定です。スリープまでの時間は「入力した数値×10 分」です。0 にするとオートスリープが無効になります（[設定ファイルの編集](https://sekigon-gonnoc.github.io/BLE-Micro-Pro/#/edit_config_file)）。
3. 生成した config.bin を、上の手順 2 の方法 B と同じようにストレージへコピーします。

> [!photo] config.json で書き換える箇所
> ![config.json のインジケータ LED とオートスリープの設定箇所](attachment/3beb7ee4e872df4ce86c631770ea2b18_MD5.jpeg)

### 書き込み手順：ZMK 版

> [!photo] BMP BOOST・ZMK 版の書き込みの流れ
> ![BMP BOOST・ZMK 版の書き込みの流れ](attachment/fw_flow_bmp_zmk.png)

- 使うファイル：使う電池の種類に合わせて選ぶ（下の表）
- 書き込みツール：なし（ファイルのドラッグ＆ドロップのみ）

| 使う電池                | 使うファイル                                 |
| ------------------- | -------------------------------------- |
| アルカリ電池              | `barebandlp_bmp_boost_zmk.uf2`         |
| ニッケル水素充電池（エネループなど） | `barebandlp_bmp_boost_zmk_eneloop.uf2` |

1. BMP BOOST をブートローダーモードにします。
	- 初めて書き込むとき：USB でつないでからマイコンの `RST` と `GND` のピンをピンセットで 2 回すばやく触れさせます。
	- 2 回目以降：左上のキー（Esc）を押したまま USB をつなぐか、USB をつないでから割り当てた Boot キーを押します（初期キーマップでは、スペースを長押ししながら Esc）。
2. PC にドライブとして認識されます。
3. uf2 ファイルを、そのドライブにコピーします。
4. コピーが終わるとドライブが消え、キーボードとして再起動します。

> [!photo] マイコンの RST と GND の位置と、ピンセットで触れさせる様子
> ![RST と GND](attachment/mcu_rst_gnd.jpg)
> 画像：BareBandLP BLUES Configurator の 3D 表示

#### 配布と違う設定にしたいとき（ビルドし直し）

キーマップは ZMK Studio で変えられるので、ビルドし直す必要はありません。スリープまでの時間や電池の残量の計算など、キーマップ以外を変えたいときは、設定ファイルを書き換えてファームウェアをビルドし直します。

設定ファイルは、リポジトリの `30_Firmware/ZMK` にあります。

| 変えたいこと    | 書き換えるファイル                                      | 書き換える設定                                                                     |
| --------- | ---------------------------------------------- | --------------------------------------------------------------------------- |
| スリープまでの時間 | `config/barebandlp.conf`                       | `CONFIG_ZMK_IDLE_SLEEP_TIMEOUT`（ミリ秒。初期値は 900000＝15 分。行頭の `#` を外して値を書く）      |
| 電池の残量の計算  | `config/barebandlp.conf`                       | `CONFIG_ZMK_NON_LIPO_MAX_MV`（100% の電圧）、`CONFIG_ZMK_NON_LIPO_MIN_MV`（0% の電圧） |
| エンコーダの回転量 | `boards/shields/barebandlp/barebandlp.overlay` | `steps`、`triggers-per-rotation`                                             |

- `config/barebandlp.conf` の電池の値は、アルカリ電池用のファームウェアで使われます。ニッケル水素充電池用の値は `build.yaml` にあります。

ビルドは、ZMK 公式の手順で行います。GitHub 上に自分用の設定リポジトリ（zmk-config）を作り、そこでビルドする方法です。

1. [ZMK のドキュメント（Installing ZMK）](https://zmk.dev/docs/user-setup) に沿って、自分用の zmk-config を GitHub に作ります。
2. `30_Firmware/ZMK` の中身（`.uf2` と README を除く）を、zmk-config のいちばん上に置きます。`config/west.yml` と `build.yaml` は、BareBandLP のもので置き換えます。
3. 上の表の設定を書き換えて push すると、GitHub Actions でビルドが始まります。
4. 終わったら、Actions タブから zip をダウンロードし、中の `.uf2` を [[#書き込み手順：ZMK 版]] と同じように書き込みます。

- ビルドがうまくいかないときは、ZMK のドキュメントの [Troubleshooting](https://zmk.dev/docs/troubleshooting/building-issues) を参照してください。

### BMP BOOST の注意事項

#### 電池の種類とファイル（ZMK 版）

- 同じファームウェアのままで電池の種類を替えても動作はしますが、残量表示がずれます。例えば、アルカリ電池用のファームウェアでエネループを使うと、残量が低めに出ます。
- `settings_reset_bmp_boost_zmk.uf2` は、ペアリング情報とキーマップの保存内容を消したいときだけ使用します。書き込んだあと、通常のファームウェアを書き直してください。

#### スリープ

共通：USB で給電しているときはスリープしません。

- QMK 版：配布の config.bin ではオートスリープを有効にしています。10 分間操作しないとスリープし、どれかのキーを押すと復帰します。
- ZMK 版：15 分操作しないとスリープします。
	- 復帰するには、==左側のキー、アローキー==のどれかを押します。

> [!photo] ZMK 版でスリープから復帰できるキー
> ![スリープから復帰できるキー](attachment/zmk_wake_keys.png)

#### インジケータ LED

光り方は QMK 版と ZMK 版でほぼ同じで、接続状態と電池残量を表します（違いは表の※）。

| 状態                 | 光り方                                              |
| ------------------ | ------------------------------------------------ |
| 起動直後               | 電池残量を点滅回数で表示（3 回＝70% より多い、2 回＝30% より多い、1 回＝それ以下） |
| 接続待ち               | 5 秒ごとに短く 2 回点滅<br>※ZMK 版はスリープするまで続く               |
| 接続したとき、接続先を切り替えたとき | 0.3 秒だけ点灯                                        |
| 接続中、スリープ中          | 消灯                                               |

## Pro Micro 互換ボード（有線）

### ATmega32U4 と RP2040 の違い

ボードに載っているマイコンで、書き込むファイルと書き込み方が決まります。どちらのボードにするかは [[#有線のマイコン：ATmega32U4 / RP2040]] を参考にしてください。

|               | ATmega32U4                                       | RP2040                               |
| ------------- | ------------------------------------------------ | ------------------------------------ |
| ボードの例         | key micro、Type-C 版 Pro Micro                     | KB2040、Elite-Pi                      |
| 書き込むファイル      | hex ファイル                                         | uf2 ファイル                             |
| 書き込み方         | Pro Micro Web Updater（ブラウザ）または QMK Toolbox で書き込む | RPI-RP2 ドライブにドラッグ＆ドロップ               |
| 初めての書き込み待ち    | RST と GND をピンセットで 2 回すばやく触れさせる                   | ボードの `BOOT` ボタンを押したまま USB をつなぐ       |
| 2 回目以降の書き込み待ち | Esc を押したまま USB をつなぐか、設定した Boot キーを押す             | Esc を押したまま USB をつなぐか、設定した Boot キーを押す |
| キーマップの変更      | Vial                                             | Vial                                 |
| アンダーグロー       | Solid/Breath/RainbowSwirl のみ。設定キーで切り替える          | 全 7 種類。Vial 上で変更可能                     |

### 書き込み手順：ATmega32U4

> [!photo] Pro Micro 互換・ATmega32U4 の書き込みの流れ
> ![Pro Micro 互換・ATmega32U4 の書き込みの流れ](attachment/fw_flow_atmega.png)

- 使うファイル：配布の `barebandlp_promicro_vial.hex`
- 書き込みツール：[Pro Micro Web Updater](https://sekigon-gonnoc.github.io/promicro-web-updater/index.html)

1. Pro Micro Web Updater を開き、ファイルを選ぶボタンで配布の .hex ファイルを選びます。
	- EEPROM の選択肢は分割キーボード用です。何も選ばず（none のまま）にします。
2. 「Flash」を押します。
3. マイコンをブートローダ（書き込み待ち）の状態にします。
	- 初めて書き込むとき：キーボードを USB で PC につなぎ、マイコンの `RST` と `GND` のピンをピンセットで 2 回すばやく触れさせます。
	- 2 回目以降：左上のキー（Esc）を押したまま USB をつなぎます。もしくは USB をつなぎ、設定した Boot キーを押します（初期キーマップでは、スペースを長押ししながら Esc）。
4. シリアルポートを選ぶ画面が出たら、新しく現れたポートを選んで接続します。
5. 書き込みが終わると、キーボードは自動で再起動します。

> [!note] QMK Toolbox で書き込む場合
> Pro Micro Web Updater でうまくいかないときは、アプリの QMK Toolbox でも書き込めます。手順は [（初心者編）自作キーボードにファームウェアを書き込む - 自作キーボード温泉街の歩き方](https://salicylic-acid3.hatenablog.com/entry/qmk-toolbox) がわかりやすいです。
> QMK Toolbox は [qmk/qmk_toolbox のリリースページ](https://github.com/qmk/qmk_toolbox/releases) から入手できます。

> [!photo] マイコンの RST と GND の位置と、ピンセットで触れさせる様子
> ![RST と GND](attachment/mcu_rst_gnd.jpg)
> 画像：BareBandLP BLUES Configurator の 3D 表示

### 書き込み手順：RP2040

> [!photo] Pro Micro 互換・RP2040 の書き込みの流れ
> ![Pro Micro 互換・RP2040 の書き込みの流れ](attachment/fw_flow_rp2040.png)

- 使うファイル：配布の `barebandlp_rp2040_vial.uf2`
- 書き込みツール：なし（ファイルのドラッグ＆ドロップのみ）

1. マイコンをブートローダ（書き込み待ち）の状態にします。
	- 初めて書き込むとき：ボードの `BOOT` ボタンを押したまま USB をつなぎます。
	- 2 回目以降：左上のキー（Esc）を押したまま USB をつなぐか、USB をつないだ状態でボードの `RST` ボタンをすばやく 2 回押します。
2. PC に `RPI-RP2` という名前のドライブが現れます。
3. 配布の .uf2 ファイルを、そのドライブにコピーします。
4. コピーが終わるとドライブが消え、キーボードとして再起動します。

### Pro Micro 互換ボードの注意事項

> [!note] 書き込みが始まらないとき
> ボードによっては、ブートローダーモードの切り替え方法が異なっている場合があります。ボードの説明書もあわせて確認してください。

> [!note] 安価な RP2040 ボードについて
> AliExpress などで売られている安価なボードの一部には、`GP26`〜`GP29` のピンがうまく働かない不具合があります。この場合、特定の列のキーが押しっぱなしになったり、反応しなかったりします。
> 購入前に [bgkendall/keyboard_mcu_list](https://github.com/bgkendall/keyboard_mcu_list) で対策済みの版かどうかを確認してください。正方形のシルクで部品を囲ってある版が該当するようです。私もこの版を購入して、不具合が出ました。

# 動作確認とトラブルシューティング

確認は、キースイッチを差す前と差したあとの 2 回に分けて行います。どちらも USB で接続した状態で行います。

1. スイッチを差す前（簡易確認）：書き込みが終わったマイコンボードをコンスルーで PCB に接続します。次に、PCB の裏面でソケットの 2 つの端子をピンセットで触れさせます。そのキーが押されたことになるので、マイコンが PC に認識されていることと、いくつかのキーが反応することを、下のキーボードテスターで確かめます。
2. スイッチを差したあと（全キーの確認）：[[#ケースの組み立て]] でスイッチを差したら、ボトムに載せる前に下のチェックリストをすべて確認します。

## キーの反応を確かめる

キーの反応は、[BareBandLP BLUES Configurator](BBLP_BLUES_configurator.html) の「キーボードテスター」で確かめます。キーコードで判定するため、初期キーマップである必要があります。ただし、どのファームウェアでも使えます。

1. Configurator を開き、右のパネルの「キーボードテスター」を選びます。
2. 「テストを始める」を押し、すべてのキーを 1 つずつ押します。反応したキーは 3D 上で緑になります。4 方向スイッチは上下左右に倒し、エンコーダは両方向に回します。左右で同じ入力のキー（音量・スペース）は、左右どちらを押したか聞かれるので答えてください。
3. 緑にならないキーは、3D 上のキーをクリックすると手動で済みにできます。それでも残ったら、「調べる」を押します。反応しないキーを PCB の配線ごとにまとめて、原因の目安を出します。

> [!photo] Configurator のキーボードテスター
> ![Configurator のキーボードテスター](attachment/keytest.png)

Vial 対応のファームウェアは、Vial（[[#Vial|使えるツール]]）の Matrix tester でも確かめられます。

- [ ] すべてのキーを 1 つずつ押し、すべて反応した
- [ ] `エンコーダを取り付けた場合` 上、左、下、右の 4 方向と回転が反応した
- [ ] `アンダーグローを採用した場合` LED 4 個が点灯した
- [ ] 無線接続を採用した場合、電池だけで起動した
	- [ ] Bluetooth で接続できる

> [!photo] Vial の Matrix tester。押したキーの色が変わる
> ![Vial の Matrix tester](attachment/18ba6cfe16c20daf8da6db4d1b7eae21_MD5.jpeg)

## よくある症状

| 症状                      | 確認すること                                                                                                             |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------ |
| 1 キーだけ反応しない             | スイッチのピン曲がり、ソケットの浮き                                                                                                 |
| 同じ行または列のキーがまとめて反応しない    | コンスルーの差し込み                                                                                                         |
| 4 方向スイッチや回転が反応しない       | エンコーダのピンのはんだ                                                                                                       |
| 電池で起動しない                | 電池の向き、電池ホルダのはんだ、スライドスイッチの位置                                                                                       |
| アンダーグローが点かない            | USB で給電しているか（電池だけのときは点かない）、ファームウェアの RGB 設定                                                                         |
| インジケータ LED が点かない        | 接続中とスリープ中は消灯が正常。QMK 版は、config.bin が BareBandLP BLUES 用になっているか、自作した場合は `reserved[1]` を 14 にしてから config.bin を生成し直したか |
| Vial／ZMK Studio に表示されない | USB で接続しているか。対応ファームウェアを書き込んでいるか                                                                                    |
| スリープから復帰しない（ZMK 版）      | 左側のキー、アローキーのどれかを押したか                                                                                               |

# ケースの組み立て

> [!note] ボトムに載せる前に全キーを確認
> スイッチを差したら、ボトムに載せてラバーバンドで留める前に、[[#動作確認とトラブルシューティング]] の手順で全キーを確かめます。

- ケースはボトム、SW プレート、デコレーションプレート（任意）から構成されています。
- お気に入りのラバーバンドで留めます。

| 部品          | 外形          | 形                                     |
| ----------- | ----------- | ------------------------------------- |
| ボトム         | 354 × 163mm | 板厚 2mm。左右の縁が上へ折れ曲がっている                |
| SW プレート 2mm | 349 × 163mm | 平板。MX スイッチ用の穴（14mm 角）                 |
| SW プレート 3mm | 349 × 163mm | 平板。MX スイッチ用の穴（14mm 角）。親指キー／アローキーの位置が空いている。 |
| デコレーションプレート | 354 × 168mm | 板厚 2mm。奥と手前の縁が下へ折れ曲がっている              |

- デコレーションプレートには中央の丸い穴のない版（nocircle）もあります。エンコーダを付けない場合は、こちらを使うとすっきりします。

## ラバーバンドを通すスリット

ケースの奥側と手前側に、左右 1 つずつ、幅 4mm のスリットがあります。

スリットに通したバンドを、ケースの左右の端へ向けて引き、短辺にかけます。

| 位置  | 使うバンド        |  本数 |
| --- | ------------ | --: |
| 奥   | 幅 25mm まで  |   2 |
| 手前  | 幅 20mm まで |   2 |

> [!photo] スリットの位置とバンドの通し方
> ![スリットとラバーバンド](attachment/bands_top.jpg)
> 画像：BareBandLP BLUES Configurator の 3D 表示

## 組み立てる

1. SW プレートと PCB を重ね、スイッチを PCB のソケットに差します。Re-Mix は、選んだ重ね順どおりに 2mm と 3mm のプレートを重ねます（[[#6. プレートの重ね順：全キー MX / Choc V2 併用|6. プレートの重ね順]]）。
2. USB でつなぎ、[[#動作確認とトラブルシューティング]] のチェックリストで全キーを確認します。
3. 一体化した SW プレートと PCB の裏面、四隅の▨部分に、厚さ 3mm のハネナイトテープをカットして貼り付けます。
4. 裏面中央の円と四角形でできた模様（6 か所）にも、厚さ 3mm のハネナイトテープをおおよそ 10mm 角にカットして貼ります。
5. 表面（SW プレート側）の四隅の同じ位置にも、ハネナイトテープを貼ります。テープの厚さはケースで異なり、Lo-Fi は 1mm、Re-Mix は 3mm です。
6. ボトムの上に載せます。
7. デコレーションプレートを使う場合は、SW プレート＋PCB の上にかぶせます。スリットに通したバンドを、ケースの左右の端へ向けて引き、短辺にかけます。
8. 完成です。

> [!photo] ハネナイトテープを貼る位置
> ![ハネナイトテープを貼る位置](attachment/hanenite_back.jpg)
> 画像：BareBandLP BLUES Configurator の 3D 表示

> [!photo] デコレーションプレートありとなし
> ![デコレーションプレートあり](attachment/deco_on.jpg)
> ![デコレーションプレートなし](attachment/deco_off.jpg)
> 画像：BareBandLP BLUES Configurator の 3D 表示

# キーマップの変更

初期キーマップのレイヤ 0（基本）は、すべてのファームウェアで同じです。スペースの長押しで切り替わるレイヤ 1（Fn レイヤ）は、有線（Pro Micro 互換ボード）と無線（BMP BOOST）で違います。

> [!photo] 初期キーマップ。レイヤ 0 は共通、レイヤ 1 は有線版
> ![初期キーマップ](attachment/keymap_default.png)
> 画像：配布ファームウェア（Pro Micro 互換ボード用）の keymap.c から作成

無線（BMP BOOST）の Fn レイヤは、QMK 版と ZMK 版で同じ割り当てです。Bluetooth の接続先の切り替えなどのキーが入っています。

> [!photo] 無線版の Fn レイヤ。QMK 版と ZMK 版で共通
> ![無線版の Fn レイヤ](attachment/zmk_fn_layer.png)

## Vial

使えるツールの例です。

1. [Vial Web](https://vial.rocks/)
2. [VIA custom UI for Vial](https://sekigon-gonnoc.github.io/via-custom-ui-for-vial/)
3. [pipette-desktop](https://github.com/darakuneko/pipette-desktop)
4. [Smiðr - Custom Keyboard Forge](https://hringdrifi.github.io/smidr/)

## ZMK

使えるツールの例です。

1. [ZMK Studio](https://zmk.studio/)
2. [ZMK Dynamic Keymapper](https://alektor-diy.github.io/zmk-dynamic-keymapper/)
3. [Smiðr - Custom Keyboard Forge](https://hringdrifi.github.io/smidr/)

- ZMK Studio は USB でつないで、ブラウザかアプリから開きます。ロック解除の操作は不要です。
- ZMK Dynamic Keymapper では、キーマップに加えて、ZMK Studio では編集できないコンボとマクロも編集できます。USB でつないで Chrome か Edge で開き、「USB で接続」から専用のポートを選びます。ロック解除の操作は不要です。
- RKJXT1F42001 を採用した場合は、エンコーダの中央ボタンのキー中央ボタンのキーを空欄（ZMK Studio では「None」、Vial では「KC_NO」）にしてください（[[#RKJXT1F42001（Re-Mix。Lo-Fi も可）|STEP 6]]）。

# フタに載せるときの配置とリストレスト

> [!photo] フタに載せた使用イメージ
> ![無印良品のフタに載せた使用イメージ](attachment/tray_persp.jpg)
> 画像：配置シミュレータ

> [!photo] フタの上の配置と寸法
> ![フタの上の配置](attachment/tray_top.jpg)
> 画像：配置シミュレータ

[重なる竹材長方形ボックス フタ（Amazon）](https://www.amazon.co.jp/dp/B0BLN55W1K?th=1&linkCode=ll2&tag=kirinsha05-22) にリストレストと一緒に載せ、トレイ（フタ）ごと傾斜をつけて使用することを想定しています。

[配置シミュレータ](BBLP_BLUES_tray.html) で、フタの内寸を入れて、キーボードとリストレストなどの置き方を確かめられます。リストレストは STEP ファイルを読み込むか、四角形・円柱で寸法を入れて置けます。

> [!photo] 配置シミュレータの画面
> ![配置シミュレータの画面](attachment/tray_screen.png)
> 画像：配置シミュレータ

## リストレストの選び方

- 分割リストレストがおすすめです。
	- 筆者は中央にスマホを置いて、[Remote Mouse](https://www.remotemouse.net/) でトラックパッドとして使用しています。
		- 横向きで使うには Pro 版が必要です。
- 一体型のリストレストを使う場合、テンキーレスサイズ用のリストレストがちょうどいいです。
	- ==横幅が 358mm 以内==のものを使用してください。
		- 木製リストレスト（FILCO）はギリギリ入りませんでした。
		- 表記より数ミリ小さい商品や、木製で個体差が大きい商品もあるため、36cm と書かれていても入るものがあるかもしれません。
	- ダイソーのアイテムで自作すると、奥行きもぴったりです（偶然）。
		- [ダイソー商品で自作！推しステッカーを挟める透明リストレスト✨ - キリン舎＠文筆店](https://kirinsha-keycaps.hatenablog.com/entry/2026/08/14/080000_1)

## 確認済みのリストレスト

### 入ったもの

- [木製パームレスト 2 個セット 長さ 10cm 左右分離タイプ](https://link.amazon/B00kRzM7Z)
- [サンワダイレクト リストレスト 200-TOK008](https://link.amazon/B0gOpiNn1)
- [サンワダイレクト リストレスト 35.8cm 200-TOK020BK](https://link.amazon/B0gg8HXt1)

### 入らなかったもの

- [FILCO キーボード専用木製リストレスト M サイズ（360mm）](https://link.amazon/B0dHKsKn7)

# 使うときの注意

- しばらく使わないとわかっているときは、電池を抜いておきます。
- BMP BOOST の ZMK 版でスリープから復帰しないときは、左側のキー、アローキーのどれかを押してください（[[#BMP BOOST の注意事項]]）。
- マイコンやスイッチを抜き差しするときの注意は、[[#作業を始める前に]] と、[[#STEP 7 マイコンを取り付ける]] の「マイコンの外し方」を確認してください。

# 問い合わせ先

- [キリン舎@自作キーキャップ（@kirinsha\_keycap） / X](https://x.com/kirinsha_keycap)
- [お問い合わせフォーム（キリン舎）](https://forms.gle/7SGxCCjMUWNwYE1DA)
	- フォームの項目に沿って相談いただくと、原因を早く絞り込めます。

