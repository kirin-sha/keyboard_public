BareBandLP BLUES で使う簡略 3D モデルのパラメータ（SolidCraft）
=================================================================

・寸法の参考: koktoh さんの BrownSugar_KBD_KiCad_Library の BrownSugar_KBD.3D/*.wrl（MIT。ライセンス表記は LICENSE_BrownSugar_KBD_KiCad_Library.txt）
・形状は干渉確認用の簡略形状です。外形はもとの WRL とほぼ同じです（ずれは最大 0.3mm 程度）。
・SolidCraft の「パラメータ」パネルで数値を変えると、形状が変わります。
・このフォルダの STEP のうち、下の 3 点と BleMicroPro_PCB.step（BLE Micro Pro の PCB。パラメータの表はありません）が、この方法で作ったものです。

■ 各モデルの主なパラメータ

[Conthrough_01x13_P2.54mm_H2.5mm]
  N     = 13         ピン数
  P     = 2.54 mm    ピッチ
  BW    = 2 mm       樹脂部の幅(X)
  BH    = 2.5 mm     樹脂部の高さ
  CT    = 0.3 mm     接点板の厚さ・幅
  CB    = 3 mm       基板下の長さ
  CU    = 3 mm       樹脂上の長さ
  CA    = -0.15 mm   接点A のX位置
  CBX   = 0.35 mm    接点B のX位置

[RAYTAC_MDBT50Q-1MV2]
  MW    = 10.5 mm    基板の幅(X)
  ML    = 15.5 mm    基板の長さ(Y)
  MT    = 0.6 mm     基板の厚さ
  SW    = 9.7 mm     シールドの幅
  SL    = 11.1 mm    シールドの長さ
  SY    = -1.8 mm    シールド中心のY
  SH    = 1.4 mm     シールドの高さ

[GCT_USB4510-03-1-A]
  SW    = 8.94 mm    シェル幅(X)
  Z0    = -1.6 mm    シェル下面Z
  Z1    = 1.56 mm    シェル上面Z
  Y0    = -3.25 mm   開口側Y
  Y1    = 3.25 mm    奥側Y
  ST    = 0.3 mm     シェル板厚
  TW    = 6.7 mm     舌片の幅
  TZ0   = -0.37 mm   舌片下面Z
  TZ1   = 0.33 mm    舌片上面Z
  NP    = 12         信号端子数
  PP    = 0.5 mm     端子ピッチ
