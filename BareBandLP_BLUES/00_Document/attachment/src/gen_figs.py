"""
BareBandLP BLUES ビルドガイドの図を作る（SVG → PNG）
  guide_flow.svg       組み立ての流れ（2 列・縦読み）
  assembly_order.svg   取り付ける順番（裏面／表面の 2 列）
  conthrough_combo.svg コンスルーの組み合わせ（ピン数ごとに色を固定、色覚多様性に配慮）
  battery_keys.svg     電池の本数とキーの数（表形式。電池 1 本は左右の 2 通り）
PDF の 2 段組（段の幅 約 84mm）でも読めるよう、横幅 190 単位・文字は 4.6 単位以上にしている。

使い方（attachment/src で実行。PNG にするのは rsvg-convert など）
  python3 gen_figs.py battery_2.png battery_0.png battery_1_left.png .
  rsvg-convert guide_flow.svg -o ../guide_flow.png  （ほかの図も同じ）
  電池の図は PNG にしてから ../battery_keys.jpg として保存する
電池の画像（Configurator の 3D 表示。同じ視点）
  battery_2.png 電池 2 本／battery_1_left.png 電池 1 本（左）／battery_0.png 電池なし
  battery_1_right.jpg 電池 1 本（右）… 電池なしの左半分と電池 2 本の右半分を合成したもの（このスクリプトが作る）
"""
import base64, io, subprocess, sys
from PIL import Image

FONT = "'Noto Sans JP','Noto Sans CJK JP','BIZ UDPGothic','Yu Gothic UI','Yu Gothic',sans-serif"
INK, LINE, CARD, NOTE = '#1f2335', '#4a5068', '#f6f7fb', '#555'
STAR = '#c2185b'
W = 190

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def text(x, y, s, size, weight=400, fill=INK, anchor='start'):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" font-family="{FONT}">{esc(s)}</text>')

def svg(h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W*4}" height="{h*4}">'
            f'<rect width="{W}" height="{h}" fill="#fff"/>'
            f'<defs><marker id="ar" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto">'
            f'<path d="M0,0 L6,3 L0,6 z" fill="{LINE}"/></marker></defs>{body}</svg>')

def arrow(points):
    d = 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in points)
    return f'<path d="{d}" fill="none" stroke="{LINE}" stroke-width="0.9" marker-end="url(#ar)"/>'

# ---------------------------------------------------------------- 組み立ての流れ
def guide_flow():
    steps = [
        ('構成を選ぶ', ['ケース、マイコン、', 'エンコーダなどを決める']),
        ('部品と工具をそろえる', ['キット、オプション、', 'ご自身で準備するもの']),
        ('はんだ付けと取り付け', ['STEP 1〜7。選んだ構成に', '必要な STEP だけ行う']),
        ('通電前のチェック', ['ブリッジ、部品の向き、', '電池の向きを確認']),
        ('ファームウェアの書き込み', ['マイコンに合うファイル', 'を書き込む']),
        ('動作確認（簡易）', ['ピンセットでソケットを', 'ショートさせて確認']),
        ('ケースの組み立て', ['スイッチを差したら', '全キーを確認してから固定']),
        ('キーマップの変更', ['Vial または ZMK Studio', 'で好みの配列にする']),
    ]
    cw, ch, gx, gy, top, left = 87, 31, 10, 9, 18, 3
    b = [text(3, 10, '組み立ての流れ', 7.5, 700)]
    pos = []
    for i, (title, desc) in enumerate(steps):
        col, row = divmod(i, 4)                     # 左の列に 1〜4、右の列に 5〜8（上から下へ読む）
        x, y = left + col * (cw + gx), top + row * (ch + gy)
        pos.append((x, y))
        b.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="2.5" fill="{CARD}" stroke="{LINE}" stroke-width="0.6"/>')
        b.append(f'<circle cx="{x+7}" cy="{y+8}" r="4.6" fill="{INK}"/>')
        b.append(text(x + 7, y + 9.9, str(i + 1), 5.4, 700, '#fff', 'middle'))
        b.append(text(x + 14, y + 10, title, 5.8, 700))
        for k, line in enumerate(desc):
            b.append(text(x + 5, y + 19.5 + k * 6.5, line, 4.8, 400, '#333'))
    for i in range(7):
        (x0, y0), (x1, y1) = pos[i], pos[i + 1]
        if i == 3:      # 4 → 5：左の列の下から右の列の上へ
            mx = left + cw + gx / 2
            b.append(arrow([(x0 + cw / 2, y0 + ch), (x0 + cw / 2, y0 + ch + 4.5), (mx, y0 + ch + 4.5),
                            (mx, top - 4.5), (x1 + cw / 2, top - 4.5), (x1 + cw / 2, y1 - 0.8)]))
        else:
            b.append(arrow([(x0 + cw / 2, y0 + ch), (x1 + cw / 2, y1 - 0.8)]))
    y = top + 4 * ch + 3 * gy + 12
    b.append(text(3, y, '無線（BMP BOOST）でも有線（Pro Micro 互換ボード）でも、', 4.6, 400, NOTE))
    b.append(text(3, y + 6.5, '流れは同じです。', 4.6, 400, NOTE))
    return svg(y + 10, ''.join(b))

# ---------------------------------------------------------------- 取り付ける順番
def assembly_order():
    back = [('STEP 1', False, 'PCB を確認', '必ず'),
            ('STEP 2', True, 'Choc V2 用ソケット', 'Choc V2 を使う場合'),
            ('STEP 3', True, 'アンダーグロー LED', 'アンダーグローを使う場合')]
    front = [('STEP 4', True, 'スライドスイッチ', '無線（有線は任意）'),
             ('STEP 5', True, '電池ホルダ', '無線'),
             ('STEP 6', True, 'エンコーダ', 'エンコーダを使う場合'),
             ('STEP 7', False, 'マイコン', '必ず')]
    cw, ch, gy, left, gx = 82, 24, 6.5, 3, 6
    top = 34
    b = [text(3, 10, '取り付ける順番', 7.5, 700),
         text(3, 18.5, '★は選択制。構成に合わない STEP は飛ばします', 4.8, 400, '#333')]
    groups = [(back, '#eef3ff', '#2e6bd6', 'PCB の裏面で作業', ''),
              (front, '#fff4e0', '#9a6a00', 'PCB の表面に取り付け', '（はんだ付けは裏から）')]
    pos = []
    for g, (items, bg, fg, label, sub) in enumerate(groups):
        gx0 = left + g * (cw + 8 + gx)
        gh = 4 * (ch + gy) + 10
        b.append(f'<rect x="{gx0}" y="{top - 9}" width="{cw + 8}" height="{gh}" rx="3" fill="{bg}"/>')
        b.append(text(gx0 + 3, top - 3, label, 4.8, 700, fg))
        if sub:
            b.append(text(gx0 + 3, top + 2.8, sub, 4.0, 400, fg))
        for i, (st, opt, name, cond) in enumerate(items):
            x = gx0 + 4
            y = top + (5 if sub else 0) + i * (ch + gy)
            pos.append((x, y))
            dash = ' stroke-dasharray="2.2 1.3"' if opt else ''
            b.append(f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="2.5" fill="#fff" stroke="{LINE}" stroke-width="0.7"{dash}/>')
            b.append(text(x + 4, y + 8.5, ('★ ' if opt else '') + st, 4.8, 700, STAR if opt else INK))
            b.append(text(x + 27, y + 8.5, name, 5.6, 700))
            b.append(text(x + 4, y + 18.5, cond, 4.5, 400, NOTE))
    for i in range(6):
        (x0, y0), (x1, y1) = pos[i], pos[i + 1]
        if i == 2:      # STEP 3 → 4：裏面の列から表面の列へ
            mx = x0 + cw + 4 + gx / 2
            b.append(arrow([(x0 + cw, y0 + ch / 2), (mx, y0 + ch / 2), (mx, y1 + ch / 2), (x1 - 0.8, y1 + ch / 2)]))
        else:
            b.append(arrow([(x0 + cw / 2, y0 + ch), (x1 + cw / 2, y1 - 0.8)]))
    y = top + 5 + 4 * (ch + gy) + 12
    for k, line in enumerate(['背の低い部品から順に取り付けます。高い部品を先に付けると、',
                              'PCB を裏返したときに安定しません。',
                              '実線の枠は全員が行う STEP、点線の枠は選んだ構成のときだけ', '行う STEP です。']):
        b.append(text(3, y + k * 6.3, line, 4.5, 400, NOTE))
    return svg(y + 4 * 6.3 + 2, ''.join(b))

# ---------------------------------------------------------------- コンスルー
# Okabe–Ito の色（色覚の多様性に配慮した配色）。同じピン数は図全体で同じ色にする
PIN = {   # (色, 薄い地, 文字用の濃い色, 塗りつぶすか)
    13: ('#D55E00', '#fbe7da', '#9c3f00', True),    # 朱・塗り
    12: ('#56B4E9', '#e2f2fb', '#1d6f9c', False),   # 空色・薄地
    6:  ('#0072B2', '#dceefa', '#005a8c', False),   # 青・薄地
    5:  ('#009E73', '#d9f2ea', '#00714f', True),    # 青緑・塗り
    4:  ('#E69F00', '#fcefd2', '#8a5f00', True),    # 橙・塗り
    3:  ('#CC79A7', '#f7e4ef', '#8f3f6c', True),    # 赤紫・塗り
}
# 色だけに頼らないよう、塗り（濃い地に白いピン）と薄地（薄い地に色のピン）も使い分ける
# 3・4・5・13 ピンは塗り、6・12 ピンは薄地

def conthrough():
    rows = [('2.5', '無線（BMP BOOST）', '13 ピン × 1 本', [13]),
            ('2.5', '有線（Pro Micro 互換ボード）', '12 ピン × 1 本', [12]),
            ('6.0', '無線（BMP BOOST）', '5＋4＋4 ピン', [5, 4, 4]),
            ('6.0', '無線（BMP BOOST）', '5＋5＋3 ピンでも可', [5, 5, 3]),
            ('6.0', '有線（Pro Micro 互換ボード）', '6＋6 ピン', [6, 6])]
    pitch, bh, r = 5.6, 7.2, 1.55
    b = [text(3, 10, 'コンスルーの組み合わせ', 7.5, 700),
         text(3, 18.5, '1 列ぶん。同じものを 2 列使います。同じピン数は同じ色・同じ塗り', 4.8, 400, '#333')]
    y = 30
    prev = None
    for h, kind, combo, parts in rows:
        if prev and prev != h:
            b.append(f'<line x1="3" y1="{y - 4}" x2="{W - 3}" y2="{y - 4}" stroke="#c9ccd6" stroke-width="0.5" stroke-dasharray="2 1.5"/>')
            y += 2
        prev = h
        b.append(text(3, y, f'高さ {h}mm', 5.2, 700))
        b.append(text(36, y, kind, 4.6, 400, '#333'))
        b.append(text(W - 3, y, combo, 5.0, 700, INK, 'end'))
        x, by = 6, y + 4
        for n in parts:
            col, bg, dark, solid = PIN[n]
            w = n * pitch + 2.2
            b.append(f'<rect x="{x:.1f}" y="{by}" width="{w:.1f}" height="{bh}" rx="1.6" fill="{col if solid else bg}" stroke="{col}" stroke-width="0.9"/>')
            for k in range(n):
                b.append(f'<circle cx="{x + 1.1 + pitch / 2 + k * pitch:.2f}" cy="{by + bh / 2:.2f}" r="{r}" fill="{'#fff' if solid else col}"/>')
            b.append(text(x + w / 2, by + bh + 5.6, f'{n} ピン', 4.6, 700, dark, 'middle'))
            x += w + 3.2
        y += 25
    y += 1
    for k, line in enumerate(['6.0mm の 12 ピン、13 ピンは市販されていないので、短いものを',
                              '並べて使います。有線は、PCB 外形に近い 2 つの穴（BAT と、',
                              'その向かいの GND）を空けて差します。']):
        b.append(text(3, y + k * 6.3, line, 4.5, 400, NOTE))
    return svg(y + 3 * 6.3 + 1, ''.join(b))

# ---------------------------------------------------------------- 電池の本数とキーの数
def battery(two, none_):
    a = Image.open(two).convert('RGB')        # 電池 2 本
    c = Image.open(none_).convert('RGB')      # 電池なし
    one_left = Image.open(sys.argv[3]).convert('RGB') if len(sys.argv) > 3 else None
    # 電池 1 本（右）：電池なしの画像の右半分を、電池 2 本の右半分に差し替える（同じ視点で撮っているので位置はそろっている）
    one_right = c.copy()
    one_right.paste(a.crop((437, 0, 878, 436)), (437, 0))
    box = (250, 30, 626, 108)                 # 変わるのは USB の左右の 3 キーずつ（上の中央）だけなので、そこを切り出す
    crops = {'two': a.crop(box), 'left': one_left.crop(box), 'right': one_right.crop(box), 'none': c.crop(box)}
    full = {'right': one_right}
    def uri(im):
        buf = io.BytesIO(); im.save(buf, 'JPEG', quality=90)
        return 'data:image/jpeg;base64,' + base64.b64encode(buf.getvalue()).decode()
    rows = [('電池 2 本', '無線', 'two', '66'),
            ('電池 1 本（左）', '無線', 'left', '69'),
            ('電池 1 本（右）', '無線', 'right', '69'),
            ('電池なし', '有線', 'none', '72')]
    iw = 116
    ih = iw * (box[3] - box[1]) / (box[2] - box[0])
    rh = ih + 5
    b = [text(3, 10, '電池の本数とキーの数', 7.5, 700),
         text(3, 18.5, 'USB の左右 3 キーずつが、電池ホルダと入れ替わります', 4.8, 400, '#333')]
    top = 26
    b.append(text(3, top + 4, '構成', 4.4, 700, NOTE))
    b.append(text(44 + iw / 2, top + 4, '上の中央（左｜USB｜右）', 4.4, 700, NOTE, 'middle'))
    b.append(text(W - 3, top + 4, 'キー数', 4.4, 700, NOTE, 'end'))
    b.append(f'<line x1="3" y1="{top + 7}" x2="{W - 3}" y2="{top + 7}" stroke="{LINE}" stroke-width="0.6"/>')
    y = top + 9
    for k, (label, kind, key, n) in enumerate(rows):
        b.append(text(3, y + rh / 2 - 0.5, label, 5.0, 700))
        b.append(text(3, y + rh / 2 + 6, kind, 4.4, 400, NOTE))
        b.append(f'<image x="44" y="{y + 2.5:.1f}" width="{iw}" height="{ih:.1f}" href="{uri(crops[key])}"/>')
        b.append(text(W - 3, y + rh / 2 + 2.5, n + ' キー', 6.0, 700, INK, 'end'))
        y += rh
        b.append(f'<line x1="3" y1="{y}" x2="{W - 3}" y2="{y}" stroke="#c9ccd6" stroke-width="0.4"/>')
    b.append(text(3, y + 7, '枠で囲んだ所が入れ替わる位置。画像：BareBandLP BLUES Configurator', 4.2, 400, NOTE))
    return svg(y + 10, ''.join(b)), crops, full

if __name__ == '__main__':
    out = sys.argv[4] if len(sys.argv) > 4 else '.'
    files = {'guide_flow': guide_flow(), 'assembly_order': assembly_order(), 'conthrough_combo': conthrough()}
    bsvg, crops, full = battery(sys.argv[1], sys.argv[2])
    files['battery_keys'] = bsvg
    for name, s in files.items():
        open(f'{out}/{name}.svg', 'w', encoding='utf-8').write(s)
    # 各構成 1 枚ずつの画像（キーボード全体）も残す
    full['right'].save(f'{out}/battery_1_right.jpg', quality=92)
    print('ok')
