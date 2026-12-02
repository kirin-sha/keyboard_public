#!/usr/bin/env python3
"""
BBLP_BLUES_PCB — JLCPCB PCBA用 SW(MX/Chocコンボソケット)位置・回転 自動補正スクリプト

背景:
  CherryMX_Choc_Hotswap_1u / _narrow フットプリント(LCSC C41430893)は、
  JLCPCBの実装プレビューでKiCadのfootprintアンカとズレて表示される。
  ズレの原因は二重で、この順番で補正する必要がある:

    (1) KiCadのPosition File出力(positions.csv)は、footprintの
        「アンカ(原点)」ではなく「バウンディングボックス(courtyard)中心」を
        基準に座標を出す。このMX/Chocコンボfootprintはボタン穴が非対称なため、
        courtyard中心とアンカ中心が一致せず、footprintごとに約1mm前後ズレる。
        → まず.kicad_pcbの実際のアンカ座標(footprintの`at`)に置き換える。

    (2) さらに、JLCPCB側が使う実装用ライブラリの基準姿勢がこのfootprintの
        アンカとも微妙に違うため、(1)を直した上でもまだ数mm以下のズレが残る。
        → 確定済みのローカル補正ベクトル(X:-0.6285mm, Y:+3.81mm、直立0°基準)を、
          各SWの設計角度ぶん回転させてから(1)の座標に加算する。
        → 回転も同時に直立0°→180°、+15°→165°、-15°→195°に補正する。

  (1)を飛ばして(2)だけ生の position.csv に足すと、courtyard中心分のズレが
  残ったまま補正がズレて乗るため、かえって位置がおかしくなる。
  このスクリプトは常に.kicad_pcbのアンカ座標を正として計算し、
  入力positions.csvのSW行のMid X/Mid Yは(基準点が何であれ)使わない。

使い方:
  python3 sw_positions.py BBLP_BLUES_PCB.kicad_pcb positions.csv positions_corrected.csv

やること:
  1. .kicad_pcbから各SWの「アンカ座標」と「設計角度」(0° / +15° / -15°)を読み取る
  2. アンカ座標を新しいMid X/Mid Yの基準にする(生CPLの値は使わない)
  3. 設計角度に応じてCPLのRotationを書き換える
       0°   -> 180°
       +15° -> 165°
       -15° (345°) -> 195°
  4. 各SWの設計角度ぶん回転させたローカル補正ベクトル(X:-0.6285mm, Y:+3.81mm)を
     アンカ座標に加算する
  5. U2(74AHCT1G125 / SOT-23-5, C20617903)のRotationを270°に書き換える
     (JLCPCBプレビューのピン1マーカと一致する値をスクショで確認済み)
  6. SW(SW1〜)とダイオード(D1〜)のLayer列を bottom に書き換える
     (KiCadはtopと出すが、JLCPCBへ出す値はbottomにする。2026-11-30 追加)
  7. 上記以外の行はそのまま出力する(Mid X/Y/Rotation/Layerは変更しない)

確定した補正値の根拠・経緯はプロジェクトメモ(jlcpcb-pcba-corrections.md)を参照。
新しい角度のSW(例えば別レイアウトで±30°など)が出てきた場合は、
ROTATION_MAP と、その角度に対応するJLCPCB側の実測補正角度をこのスクリプトに追記すること。
"""

import re
import csv
import math
import sys

# 確定済みのローカル補正ベクトル(直立0°基準、mm) — アンカ座標に加算する分
OFFSET_X = 0.6215 - 1.25   # = -0.6285
OFFSET_Y = 3.81

# 個別部品のRotation上書き(JLCPCBプレビューで確認済みの値)
ROTATION_OVERRIDES = {
    "U2": 270.0,  # SOT-23-5 74AHCT1G125: KiCad出力の180° -> 270°
}

# Layer(top/bottom)をbottomに書き換える部品の名前パターン(JLCPCB側の実装面に合わせる)
# KiCadのPosition Fileはtopと出すが、SW(MX/Chocコンボ)とダイオード(D系)はbottom指定にする
BOTTOM_LAYER_PATTERN = re.compile(r"^(SW|D)\d+$")

# 設計角度 -> JLCPCB CPL上のRotation の対応表
ROTATION_MAP = {
    0.0: 180.0,
    15.0: 165.0,
    -15.0: 195.0,
    345.0: 195.0,  # KiCadが345°表記で出す場合の別名
}


def rotate(theta_deg, x, y):
    t = math.radians(theta_deg)
    return (
        math.cos(t) * x - math.sin(t) * y,
        math.sin(t) * x + math.cos(t) * y,
    )


def load_sw_anchors(kicad_pcb_path):
    """各SWの (アンカX, アンカY[符号反転済み], 設計角度) を返す。"""
    with open(kicad_pcb_path, "r", encoding="utf-8") as f:
        content = f.read()

    starts = [m.start() for m in re.finditer(r'\(footprint "', content)]
    anchors = {}
    for s in starts:
        chunk = content[s:s + 3000]
        ref_m = re.search(r'\(property "Reference" "([^"]+)"', chunk)
        ref = ref_m.group(1) if ref_m else None
        if not ref or not ref.startswith("SW"):
            continue
        at_m = re.search(r'\(at ([\-\d\.]+) ([\-\d\.]+)(?: ([\-\d\.]+))?\)', chunk)
        if not at_m:
            continue
        x, y, ang = at_m.groups()
        # KiCadの内部Y軸とCPL(Mid Y)の符号は逆なので反転しておく
        anchors[ref] = (float(x), -float(y), float(ang) if ang else 0.0)
    return anchors


def correct_positions(kicad_pcb_path, positions_in_path, positions_out_path):
    sw_anchors = load_sw_anchors(kicad_pcb_path)

    with open(positions_in_path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames
        rows = list(reader)

    unmatched_angles = set()
    missing_anchor = []

    for row in rows:
        designator = row["Designator"]
        if BOTTOM_LAYER_PATTERN.match(designator):
            row["Layer"] = "bottom"
        if designator in ROTATION_OVERRIDES:
            row["Rotation"] = str(ROTATION_OVERRIDES[designator])
            continue
        if not designator.startswith("SW"):
            continue

        if designator not in sw_anchors:
            missing_anchor.append(designator)
            continue

        anchor_x, anchor_y, theta = sw_anchors[designator]
        dx, dy = rotate(theta, OFFSET_X, OFFSET_Y)

        # 生CPLの値(courtyard中心基準)は使わず、アンカ座標を基準に置き換える
        row["Mid X"] = f"{anchor_x + dx:.6f}"
        row["Mid Y"] = f"{anchor_y + dy:.6f}"

        if theta in ROTATION_MAP:
            row["Rotation"] = str(ROTATION_MAP[theta])
        else:
            unmatched_angles.add(theta)

    with open(positions_out_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    if missing_anchor:
        print(
            "警告: positions.csvにあるがBBLP_BLUES_PCB.kicad_pcbに見つからなかったSW "
            f"(補正せずそのまま出力): {sorted(missing_anchor)}",
            file=sys.stderr,
        )

    if unmatched_angles:
        print(
            "警告: ROTATION_MAPに登録されていない設計角度のSWがありました "
            f"(位置は補正済み、回転は据え置き): {sorted(unmatched_angles)}",
            file=sys.stderr,
        )
        print(
            "→ 新しい角度です。JLCPCBプレビューで実測補正角度を確認し、"
            "スクリプト冒頭のROTATION_MAPに追記してください。",
            file=sys.stderr,
        )

    print(f"補正完了: {positions_out_path}")
    print("注意: SW・D系のLayerをbottomにしました。それ以外のLayerは変更していません。")


def main():
    if len(sys.argv) != 4:
        print(
            "使い方: python3 sw_positions.py <BBLP_BLUES_PCB.kicad_pcb> "
            "<positions.csv> <positions_corrected.csv>",
            file=sys.stderr,
        )
        sys.exit(1)

    kicad_pcb_path, positions_in_path, positions_out_path = sys.argv[1:4]
    correct_positions(kicad_pcb_path, positions_in_path, positions_out_path)


if __name__ == "__main__":
    main()
