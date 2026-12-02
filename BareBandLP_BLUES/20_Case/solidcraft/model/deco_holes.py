#!/usr/bin/env python3
"""STEP（KiCad出力の板）の穴形状を、SolidCraftテンプレートの天板に開ける。

穴の加工ルール
  | 穴                          | デコ板            | プレート            |
  | 円                          | そのまま          | そのまま            |
  | 1u（19.05角）が収まる穴     | +0.5mm・全角R1    | オフセットなし・全角R1 |
  | それ以外（スイッチ穴など）  | オフセットなし・R0.5 | オフセットなし・R0.5 |
  ・角Rは穴の大きさで決まり、オフセットは部品の種類で決まる
  ・部品の種類はテンプレート名から自動判定（"plate" を含めばプレート、"deco" ならデコ板）。
    判定できないときは --part deco|plate で指定する

処理
  1. STEPの最上面を取り、外形以外のループ（穴）をすべて取り出す
  2. 上の表どおりにオフセット・フィレットする（凸角・凹角とも）
  3. テンプレート末尾に「スケッチ＋貫通カット」の2フィーチャーを追加して保存
     スケッチ面の高さ：デコ板 "H"、プレート "Z0 + T"（--plane-distance で変更可）

使い方:
  python3 deco_holes.py template.solidcraft board.step out.solidcraft [--part auto|deco|plate]

依存: cadquery-ocp, shapely（pip install cadquery-ocp shapely）
"""
import argparse, json, math, sys, zipfile

from shapely.geometry import Polygon
from shapely.geometry.polygon import orient

from OCP.STEPControl import STEPControl_Reader
from OCP.TopExp import TopExp_Explorer
from OCP.TopAbs import TopAbs_FACE, TopAbs_WIRE
from OCP.BRepAdaptor import BRepAdaptor_Surface, BRepAdaptor_Curve
from OCP.GeomAbs import GeomAbs_Plane, GeomAbs_Circle, GeomAbs_Line
from OCP.BRepTools import BRepTools, BRepTools_WireExplorer
from OCP.BRep import BRep_Tool
from OCP.TopoDS import TopoDS


# ---------------------------------------------------------------- STEP読込
def read_holes(step_path):
    r = STEPControl_Reader()
    if r.ReadFile(step_path) != 1:
        sys.exit(f"STEPを読めません: {step_path}")
    r.TransferRoots()
    shape = r.OneShape()

    top = None
    ex = TopExp_Explorer(shape, TopAbs_FACE)
    while ex.More():
        f = TopoDS.Face(ex.Current())
        s = BRepAdaptor_Surface(f)
        if s.GetType() == GeomAbs_Plane:
            pl = s.Plane()
            if abs(pl.Axis().Direction().Z()) > 0.999:
                z = pl.Location().Z()
                if top is None or z > top[1]:
                    top = (f, z)
        ex.Next()
    if top is None:
        sys.exit("水平な面が見つかりません")
    face = top[0]
    outer = BRepTools.OuterWire_s(face)

    holes = []
    we = TopExp_Explorer(face, TopAbs_WIRE)
    while we.More():
        w = TopoDS.Wire(we.Current())
        if not w.IsSame(outer):
            e = BRepTools_WireExplorer(w, face)
            edges = []
            while e.More():
                c = BRepAdaptor_Curve(e.Current())
                edges.append((c.GetType(), c, e.CurrentVertex()))
                e.Next()
            if len(edges) == 1 and edges[0][0] == GeomAbs_Circle:
                ci = edges[0][1].Circle()
                holes.append(("circle", (ci.Location().X(), ci.Location().Y()), ci.Radius()))
            elif all(t == GeomAbs_Line for t, _, _ in edges):
                pts = []
                for _, _, v in edges:
                    p = BRep_Tool.Pnt_s(v)
                    pts.append((p.X(), p.Y()))
                holes.append(("poly", pts))
            else:
                # 直線と円弧が混ざる穴は、細かく折れ線化して扱う
                pts = []
                for t, c, _ in edges:
                    n = 2 if t == GeomAbs_Line else 24
                    a, b = c.FirstParameter(), c.LastParameter()
                    if c.Edge().Orientation() == 1:  # REVERSED
                        a, b = b, a
                    for i in range(n - 1):
                        p = c.Value(a + (b - a) * i / (n - 1))
                        pts.append((p.X(), p.Y()))
                holes.append(("poly", pts))
                print("注意: 円弧を含む穴を折れ線近似しました", file=sys.stderr)
        we.Next()
    return holes


# ---------------------------------------------------------------- 幾何
def offset_polygon(pts, d):
    P = orient(Polygon(pts), 1.0)
    Q = P.buffer(d, join_style=2, mitre_limit=1e3).simplify(1e-6)
    if Q.geom_type != "Polygon":
        sys.exit("オフセット後に穴が分裂/結合しました")
    Q = orient(Q, 1.0)
    return list(Q.exterior.coords)[:-1]


def fillet_polygon(pts, R):
    """CCWポリゴンの全頂点にRのフィレット。戻り値: [('L',p,q) | ('A',start,end,center)] (円弧はCCW)"""
    n = len(pts)
    info = []
    for k in range(n):
        a, b, c = pts[k - 1], pts[k], pts[(k + 1) % n]
        u1 = _unit(b[0] - a[0], b[1] - a[1])
        u2 = _unit(c[0] - b[0], c[1] - b[1])
        cr = u1[0] * u2[1] - u1[1] * u2[0]
        dt = u1[0] * u2[0] + u1[1] * u2[1]
        th = math.atan2(cr, dt)
        info.append(dict(p=b, u1=u1, u2=u2, th=th, r=R, t=R * math.tan(abs(th) / 2)))
    # 短い辺で隣のフィレット同士がぶつかる場合は半径を縮める
    for k in range(n):
        i, j = info[k], info[(k + 1) % n]
        L = math.dist(i["p"], j["p"])
        if i["t"] + j["t"] > L + 1e-9:
            s = L / (i["t"] + j["t"])
            for q in (i, j):
                q["r"] *= s; q["t"] *= s
            print(f"注意: 辺長 {L:.3f} mm の両端でフィレットを R{i['r']:.3f} に縮小", file=sys.stderr)
    segs = []
    for k in range(n):
        q = info[k]
        T1 = (q["p"][0] - q["u1"][0] * q["t"], q["p"][1] - q["u1"][1] * q["t"])
        T2 = (q["p"][0] + q["u2"][0] * q["t"], q["p"][1] + q["u2"][1] * q["t"])
        q["T1"], q["T2"] = T1, T2
    for k in range(n):
        q, nx = info[k], info[(k + 1) % n]
        if abs(q["th"]) > 1e-6 and q["t"] > 1e-9:
            left = (-q["u1"][1], q["u1"][0])
            sgn = 1 if q["th"] > 0 else -1
            C = (q["T1"][0] + sgn * left[0] * q["r"], q["T1"][1] + sgn * left[1] * q["r"])
            segs.append(("A", q["T1"], q["T2"], C) if sgn > 0 else ("A", q["T2"], q["T1"], C))
        if math.dist(q["T2"], nx["T1"]) > 1e-6:
            segs.append(("L", q["T2"], nx["T1"]))
    return segs


def _unit(x, y):
    l = math.hypot(x, y)
    return (x / l, y / l)


def is_key_hole(pts, key, tol):
    """1u四方の正方形が入るか。穴の向きに合わせた正方形で、内側へ key/2 縮めて残るかで判定。"""
    P = orient(Polygon(pts), 1.0)
    # 最長辺の向きに回転させて軸平行にし、四角い（ミター）縮小で判定
    from shapely import affinity
    c = list(P.exterior.coords)
    best = max(range(len(c) - 1), key=lambda k: math.dist(c[k], c[k + 1]))
    ang = math.degrees(math.atan2(c[best + 1][1] - c[best][1], c[best + 1][0] - c[best][0]))
    Q = affinity.rotate(P, -ang, origin=(0, 0))
    return not Q.buffer(-(key / 2 - tol), join_style=2, cap_style=3).is_empty


# ---------------------------------------------------------------- SolidCraftスケッチ
class SketchBuilder:
    def __init__(self):
        self.points = [{"fixed": True, "id": "origin", "pos": [0.0, 0.0]}]
        self.curves = []
        self.np = self.nl = self.na = 0
        self._idx = {}

    def pt(self, xy):
        key = (round(xy[0], 6), round(xy[1], 6))  # 同一点の判定だけに使う。座標そのものは丸めない（SolidCraftの閉じ判定は1e-6）
        if key in self._idx:
            return self._idx[key]
        self.np += 1
        self.points.append({"fixed": True, "id": f"p{self.np}", "pos": [float(xy[0]), float(xy[1])]})
        self._idx[key] = len(self.points) - 1
        return self._idx[key]

    def line(self, a, b):
        self.nl += 1
        self.curves.append({"a": self.pt(a), "b": self.pt(b), "construction": False,
                            "id": f"l{self.nl}", "type": "line"})

    def arc(self, a, b, c):  # CCW a -> b
        self.na += 1
        ia, ib = self.pt(a), self.pt(b)
        self.points.append({"fixed": True, "id": f"a{self.na}.center",
                            "pos": [float(c[0]), float(c[1])]})
        self.curves.append({"a": ia, "b": ib, "c": len(self.points) - 1, "construction": False,
                            "id": f"a{self.na}", "type": "arc"})

    def circle(self, c, r):
        e = (c[0] + r, c[1]); w = (c[0] - r, c[1])
        self.arc(e, w, c); self.arc(w, e, c)

    def sketch(self):
        return {"constraints": [], "counters": {"a": self.na, "k": 0, "l": self.nl, "p": self.np},
                "curves": self.curves, "points": self.points}


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("template"); ap.add_argument("step"); ap.add_argument("out")
    ap.add_argument("--part", choices=["auto", "deco", "plate"], default="auto",
                    help="部品の種類。auto はテンプレート名から判定")
    ap.add_argument("--offset", type=float, default=None,
                    help="1uが収まる穴のオフセット。既定：デコ板 0.5 / プレート 0")
    ap.add_argument("--fillet", type=float, default=1.0)
    ap.add_argument("--dx", type=float, default=0.0)
    ap.add_argument("--dy", type=float, default=0.0)
    ap.add_argument("--name", default=None, help="追加するフィーチャー名（既定 DecoHoles / PlateHoles）")
    ap.add_argument("--process-circles", action="store_true",
                    help="円の穴もオフセットする（既定では円はそのまま写す）")
    ap.add_argument("--key-size", type=float, default=19.05,
                    help="この寸法の正方形（向きは問わない）が収まる穴をキー穴とみなす")
    ap.add_argument("--key-tol", type=float, default=0.05, help="キー穴判定の許容差 mm")
    ap.add_argument("--small-fillet", type=float, default=0.5,
                    help="小さな穴の角R（0で直角のまま）")
    ap.add_argument("--plane-distance", default=None,
                    help="スケッチ面のXYからの高さ（式可）。既定：デコ板 H / プレート Z0 + T")
    ap.add_argument("--dump", help="計算した穴形状をJSONで書き出す（検証用）")
    a = ap.parse_args()

    with zipfile.ZipFile(a.template) as z:
        files = {n: z.read(n) for n in z.namelist()}
    doc = json.loads(files["document.json"])

    part = a.part
    if part == "auto":
        import os
        label = (os.path.basename(a.template) + " " + doc.get("name", "")).lower().replace("template", "")  # "template" 内の "plate" を除外
        hits = [p for p in ("plate", "deco") if p in label]
        if len(hits) != 1:
            sys.exit(f"部品の種類を判定できません（{label!r}）。--part deco か --part plate を指定してください")
        part = hits[0]
        print(f"部品の種類：{'プレート' if part == 'plate' else 'デコ板'}（テンプレート名から自動判定）", file=sys.stderr)
    else:
        print(f"部品の種類：{'プレート' if part == 'plate' else 'デコ板'}（指定）", file=sys.stderr)
    if a.offset is None:
        a.offset = 0.0 if part == "plate" else 0.5
    if a.plane_distance is None:
        a.plane_distance = "Z0 + T" if part == "plate" else "H"
    if a.name is None:
        a.name = "PlateHoles" if part == "plate" else "DecoHoles"
    pnames = {p["name"] for p in doc.get("params", [])}
    import re
    missing = [v for v in re.findall(r"[A-Za-z_]\w*", a.plane_distance) if v not in pnames]
    if missing:
        sys.exit(f"スケッチ面の式 {a.plane_distance!r} の {missing} がテンプレートのパラメータにありません。--plane-distance を指定してください")
    print(f"1uが収まる穴：+{a.offset} mm・R{a.fillet} ／ その他：R{a.small_fillet} ／ スケッチ面 {a.plane_distance}", file=sys.stderr)

    holes = read_holes(a.step)
    sb = SketchBuilder()
    dump = []
    for h in holes:
        if h[0] == "circle":
            c = (h[1][0] + a.dx, h[1][1] + a.dy)
            r = h[2] + (a.offset if a.process_circles else 0.0)
            sb.circle(c, r); dump.append({"circle": c, "r": r})
            print(f"円 Φ{2*h[2]:.3f} @({c[0]:.2f},{c[1]:.2f}) → Φ{2*r:.3f}", file=sys.stderr)
        else:
            pts = [(x + a.dx, y + a.dy) for x, y in h[1]]
            area = Polygon(pts).area
            if not is_key_hole(pts, a.key_size, a.key_tol):
                pts = list(orient(Polygon(pts), 1.0).exterior.coords)[:-1]
                if a.small_fillet > 0:
                    segs = fillet_polygon(pts, a.small_fillet)
                else:
                    n = len(pts)
                    segs = [("L", pts[k], pts[(k + 1) % n]) for k in range(n)]
                print(f"小穴 {area:.1f} mm² @({pts[0][0]:.2f},{pts[0][1]:.2f}) → キー穴でない：オフセットなし・角R{a.small_fillet}", file=sys.stderr)
            else:
                src = offset_polygon(pts, a.offset) if a.offset > 0 else list(orient(Polygon(pts), 1.0).exterior.coords)[:-1]
                segs = fillet_polygon(src, a.fillet)
            for s in segs:
                sb.line(s[1], s[2]) if s[0] == "L" else sb.arc(s[1], s[2], s[3])
            dump.append({"segs": segs})
    if a.dump:
        json.dump(dump, open(a.dump, "w"))

    nid = doc["next_id"]
    sk_id, cut_id = nid, nid + 1
    new_feats = []
    new_feats.append({
        "id": sk_id, "name": a.name + "Sketch",
        "plane": {"base": {"name": "XY", "type": "origin"}, "distance": a.plane_distance, "type": "offset"},
        "sketch": sb.sketch(), "suppressed": False, "type": "sketch"})
    new_feats.append({
        "extent": {"convention": "legacy_per_side", "direction": "negative", "distance": "0", "through_all": True},
        "id": cut_id, "name": a.name, "operation": "cut", "param_names": [],
        "profiles": {"type": "all"}, "sketch": sk_id, "suppressed": False, "type": "extrude"})
    # 板金の部品では、最後の展開/折り戻しの直後に入れる。その後ろにある角R（fillet）などは
    # 穴カットより後に残す（SolidCraftでは板金ボディへのカットが、先に付けた角Rを消すため）
    feats = doc["features"]
    sheet_idx = [i for i, f in enumerate(feats) if f.get("type", "").startswith("sheet_")]
    pos = sheet_idx[-1] + 1 if sheet_idx else len(feats)
    doc["features"] = feats[:pos] + new_feats + feats[pos:]
    print("穴カットの位置：" + (feats[pos - 1]["name"] + " の直後" if pos < len(feats) else "最後"), file=sys.stderr)
    doc["next_id"] = nid + 2
    if "marker" in doc:
        doc["marker"] = cut_id
    doc.setdefault("visibility", {}).setdefault("hidden_sketches", []).append(sk_id)
    files["document.json"] = json.dumps(doc, ensure_ascii=False, separators=(",", ":")).encode()

    with zipfile.ZipFile(a.out, "w", zipfile.ZIP_DEFLATED) as z:
        for n in ["document.json"] + [n for n in files if n != "document.json"]:
            z.writestr(n, files[n])
    print(f"穴 {len(holes)} 個 / 曲線 {len(sb.curves)} 本 → {a.out}")


if __name__ == "__main__":
    main()
