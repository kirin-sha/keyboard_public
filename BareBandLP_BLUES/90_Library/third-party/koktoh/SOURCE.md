# 出典

- リポジトリ: https://github.com/koktoh/BrownSugar_KBD_KiCad_Library
- 作者: koktoh
- ライセンス: MIT（`BrownSugar_KBD/LICENSE`、`BrownSugar_KBD.3D/keycap_model/LICENSE`、元のまま）
  - 例外: `BrownSugar_KBD.3D/keyswitch_model/`（スイッチとソケットの3Dモデル）は、上流で submodule として入っている [koktoh/keyswitch_model](https://github.com/koktoh/keyswitch_model) のもので、ライセンスは [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)（非営利・継承）です。MIT ではありません。使い方の注意は作者の記事 [キースイッチの 3D モデルに関する注意事項](https://koktoh.hatenablog.com/entry/2023/07/01/031414) を見てください。
- 入手方法: GitHub から ZIP でダウンロード
- 同梱範囲: BleMicroPro / RGBLED_SK6812MINI-E_underglow のフットプリント、シンボル（.lib/.dcm）、BareBandLP で使う3Dモデルのみ
- Kirin-sha による変更
  - BleMicroPro.kicad_mod の3Dモデル参照を WRL から `kirin-lib.3dshapes` の STEP に変更
  - `SK6812MINI-E.wrl` を STEP に形式変換して `SK6812MINI-E.step` を追加し、RGBLED_SK6812MINI-E_underglow.kicad_mod の3Dモデル参照をそれに変更
