"""ファームウェアの書き込みの章の図（ビルドガイド用）

  firmware_map.svg       マイコンごとのファームウェアと書き込み方（章の最初）
  fw_flow_bmp_qmk.svg    BMP BOOST・QMK 版（config.bin）の書き込みの流れ
  fw_flow_bmp_zmk.svg    BMP BOOST・ZMK 版（.uf2）の書き込みの流れ
  fw_flow_atmega.svg     Pro Micro 互換（ATmega32U4）の書き込みの流れ
  fw_flow_rp2040.svg     Pro Micro 互換（RP2040）の書き込みの流れ

PDF の 2 段組の 1 段（幅 約 84mm）に入れても読めるように、図の幅を 170 にして縦に積む。
1 単位 ≒ 0.5mm になるので、本文の文字は 5.4（≒ 2.7mm）、見出しは 6.2 以上にしてある。

使い方（attachment/src で実行）
  python3 gen_fw_figs.py .
  rsvg-convert -z 8 fw_flow_bmp_zmk.svg -o ../fw_flow_bmp_zmk.png  （ほかの図も同じ）
文字はアウトライン化していないので、SVG をそのまま Affinity などで直せる。
"""
import sys

FONT = "'Noto Sans JP','Noto Sans CJK JP','BIZ UDPGothic','Yu Gothic UI','Yu Gothic',sans-serif"
INK, LINE, SUB, CARD = '#1f2335', '#4a5068', '#5a5f73', '#f6f7fb'
FILEBG, FILELINE = '#fff8e5', '#c9a227'
# マイコン（ファームウェア）ごとの色。概要の図と流れの図でそろえる
TINT = {
    'qmk':    ('#e8eefc', '#3d5a99'),
    'zmk':    ('#e3f4ec', '#2f7d5b'),
    'atmega': ('#fdf1df', '#9a6418'),
    'rp2040': ('#fbe6ee', '#a33a63'),
}
W = 170
BODY, HEAD, TITLE, SMALL = 5.4, 6.2, 7.0, 4.8

# ---- 文字幅の確認（はみ出しを見つけるため。フォントが無ければ概算） ----
try:
    from PIL import ImageFont
    _f = {}
    def tw(s, size, bold=False):
        key = (size, bold)
        if key not in _f:
            path = '/usr/share/fonts/opentype/noto/NotoSansCJK-%s.ttc' % ('Bold' if bold else 'Regular')
            _f[key] = ImageFont.truetype(path, int(size * 20), index=0)
        return _f[key].getlength(s) / 20
except Exception:
    def tw(s, size, bold=False):
        return sum(size if ord(c) > 0x2000 else size * 0.56 for c in s)

WARN = []
def check(s, size, maxw, bold=False):
    w = tw(s, size, bold)
    if w > maxw:
        WARN.append(f'はみ出し {w:.1f} > {maxw:.1f}: {s}')

def esc(s):
    return s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

def text(x, y, s, size, weight=400, fill=INK, anchor='start', maxw=None):
    if maxw: check(s, size, maxw, weight >= 700)
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" font-family="{FONT}">{esc(s)}</text>')

def rect(x, y, w, h, fill, stroke=LINE, sw=0.6, r=3):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'

def svg(h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h:.1f}" width="{W*4}" height="{h*4:.0f}">'
            f'<rect width="{W}" height="{h:.1f}" fill="#fff"/>{body}</svg>')

def down_arrow(cx, y0, y1):
    return (f'<path d="M{cx:.1f},{y0:.1f} L{cx:.1f},{y1-3:.1f}" stroke="{LINE}" stroke-width="1"/>'
            f'<path d="M{cx-3:.1f},{y1-3.5:.1f} L{cx+3:.1f},{y1-3.5:.1f} L{cx:.1f},{y1:.1f} z" fill="{LINE}"/>')

LH = 7.4          # 本文の行送り
PAD = 4           # 枠の内側の余白
NUM_R = 4.6

def flow(title, key, steps, files, note=None):
    """steps: [(見出し, [本文の行...]), ...]  files: [(ファイル名, 説明), ...]"""
    bg, accent = TINT[key]
    b = [text(4, 9, title, TITLE, 700, maxw=W - 8)]
    y = 15
    x0, cw = 4, W - 8
    tx = x0 + PAD + NUM_R * 2 + 4          # 見出し・本文の左端
    for i, (head, lines) in enumerate(steps):
        h = PAD + 7 + len(lines) * LH + 1.5
        b.append(rect(x0, y, cw, h, CARD))
        b.append(f'<rect x="{x0:.1f}" y="{y:.1f}" width="2.4" height="{h:.1f}" fill="{accent}"/>')
        cx, cy = x0 + PAD + NUM_R + 1, y + PAD + 3.2
        b.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{NUM_R}" fill="{INK}"/>')
        b.append(text(cx, cy + 2.1, str(i + 1), 5.6, 700, '#fff', 'middle'))
        b.append(text(tx, cy + 2.2, head, HEAD, 700, maxw=x0 + cw - tx - PAD))
        ly = y + PAD + 7 + LH - 1.6
        for ln in lines:
            bold = ln.startswith('**')
            s = ln.strip('*')
            b.append(text(tx, ly, s, BODY, 700 if bold else 400, INK if bold else '#33384a', maxw=x0 + cw - tx - PAD))
            ly += LH
        y += h
        if i < len(steps) - 1:
            b.append(down_arrow(cx, y + 0.8, y + 6.2))
            y += 7
    if files:
        y += 5
        rows = sum(2 for _ in files)
        h = PAD + 7 + rows * 6.4 + (LH if note else 0) + 1
        b.append(rect(x0, y, cw, h, FILEBG, FILELINE, 0.7))
        b.append(text(x0 + PAD, y + PAD + 4, '配布ファイル', HEAD, 700))
        fy = y + PAD + 7 + 5
        for name, desc in files:
            b.append(text(x0 + PAD + 1, fy, name, 5.0, 700, maxw=cw - PAD * 2 - 1))
            b.append(text(x0 + PAD + 4, fy + 6.2, desc, SMALL, 400, SUB, maxw=cw - PAD * 2 - 4))
            fy += 12.8
        if note:
            b.append(text(x0 + PAD + 1, fy + 0.6, note, SMALL, 400, SUB, maxw=cw - PAD * 2 - 1))
        y += h
    return svg(y + 4, ''.join(b))

def firmware_map():
    b = [text(4, 9, 'マイコンごとのファームウェアと書き込み方', TITLE, 700, maxw=W - 8)]
    groups = [
        ('BMP BOOST（無線）', 'QMK 版と ZMK 版のどちらか一方を選ぶ', [
            ('qmk', ['QMK 版'], [('ファイル', 'config.bin'), ('書き込み', 'ストレージにコピー'), ('', 'または Web Configurator'), ('キーマップ', 'Vial')]),
            ('zmk', ['ZMK 版'], [('ファイル', '電池別の .uf2（2 種類）'), ('書き込み', 'ドライブにコピー'), ('キーマップ', 'ZMK Studio')]),
        ]),
        ('Pro Micro 互換ボード（有線）', 'ボードのマイコンでファイルが決まる', [
            ('atmega', ['ATmega32U4'], [('ファイル', '…_promicro_vial.hex'), ('書き込み', 'Pro Micro Web Updater'), ('キーマップ', 'Vial')]),
            ('rp2040', ['RP2040'], [('ファイル', '…_rp2040_vial.uf2'), ('書き込み', 'ドライブにコピー'), ('キーマップ', 'Vial')]),
        ]),
    ]
    y = 15
    x0, cw = 4, W - 8
    LW = 48                      # 左の名前の列
    for gname, gsub, items in groups:
        b.append(f'<rect x="{x0}" y="{y:.1f}" width="{cw}" height="15" rx="3" fill="{INK}"/>')
        b.append(text(x0 + 4, y + 6.6, gname, HEAD, 700, '#fff', maxw=cw - 8))
        b.append(text(x0 + 4, y + 12.4, gsub, SMALL, 400, '#d5d8e6', maxw=cw - 8))
        y += 17
        for key, names, rows in items:
            bg, accent = TINT[key]
            h = 5 + len(rows) * 6.6 + 1.5
            b.append(rect(x0, y, cw, h, bg))
            b.append(f'<rect x="{x0:.1f}" y="{y:.1f}" width="2.4" height="{h:.1f}" fill="{accent}"/>')
            ny = y + h / 2 + 2.2 - (len(names) - 1) * 3.3
            for n in names:
                b.append(text(x0 + 5, ny, n, HEAD, 700, accent, maxw=LW - 6)); ny += 6.6
            b.append(f'<path d="M{x0+LW:.1f},{y+3:.1f} L{x0+LW:.1f},{y+h-3:.1f}" stroke="#c4c8d6" stroke-width="0.5"/>')
            ry = y + 5 + 3.4
            for lab, val in rows:
                if lab: b.append(text(x0 + LW + 4, ry, lab, SMALL, 400, SUB))
                b.append(text(x0 + LW + 31, ry, val, 5.1, 700 if lab == 'ファイル' else 400, maxw=cw - LW - 31 - 3))
                ry += 6.6
            y += h + 2.5
        y += 3
    return svg(y + 1, ''.join(b))

BOOT2 = ['**2 回目以降**', 'Esc を押したまま USB をつなぐ。', 'またはスペース長押し＋Esc。']

FIGS = {
    'firmware_map': firmware_map,
    'fw_flow_bmp_qmk': lambda: flow('BMP BOOST・QMK 版の書き込みの流れ', 'qmk', [
        ('BMP BOOST を最新にする', ['BLE Micro Pro Web Configurator で、', 'ブートローダとアプリケーションを', '最新版にアップデートします。']),
        ('config.bin を書き込む', ['次のどちらかの方法で書き込みます。', '**方法 A：Web Configurator', 'Edit config → upload your own →', 'Update → config.bin を選んで接続。', '**方法 B：ストレージにコピー', 'USB でつなぎ、現れたストレージに', 'config.bin をドラッグ＆ドロップ。']),
        ('電源を入れ直す', ['USB を抜き差しし、キーボードとして', '認識されることを確かめます。']),
    ], [('config.bin', 'BareBandLP BLUES 用の設定ファイル')],
        '違う設定にしたいときは bmp-vial-config-generator で作る'),
    'fw_flow_bmp_zmk': lambda: flow('BMP BOOST・ZMK 版の書き込みの流れ', 'zmk', [
        ('ファイルを選ぶ', ['使う電池に合わせて選びます。', 'アルカリ電池：…_zmk.uf2', 'ニッケル水素充電池：…_zmk_eneloop.uf2']),
        ('書き込み待ちにする', ['USB で PC につなぎ、ブートローダ', 'モードにします。', '**初めて', 'RST と GND を 2 回すばやく触れさせる。'] + BOOT2),
        ('.uf2 をコピーする', ['PC に現れたドライブへ、', '① のファイルをコピーします。']),
        ('自動で再起動する', ['ドライブが消え、キーボードとして', '動きはじめます。初回だけ、', 'もう一度自動で再起動します。']),
    ], [('barebandlp_bmp_boost_zmk.uf2', 'アルカリ電池用'),
        ('barebandlp_bmp_boost_zmk_eneloop.uf2', 'ニッケル水素充電池（エネループなど）用'),
        ('settings_reset_bmp_boost_zmk.uf2', 'ペアリング情報とキーマップを消すとき用')]),
    'fw_flow_atmega': lambda: flow('Pro Micro 互換・ATmega32U4 の書き込みの流れ', 'atmega', [
        ('.hex を選ぶ', ['Chrome で Pro Micro Web Updater を開き、', '配布の .hex を選びます。', 'EEPROM の選択肢は none のまま。']),
        ('USB でつなぎ「Flash」', ['キーボードを USB で PC につなぎ、', '「Flash」を押します。']),
        ('書き込み待ちにする', ['**初めて', 'RST と GND を 2 回すばやく触れさせる。'] + BOOT2),
        ('ポートを選ぶ', ['新しく現れたシリアルポートを選んで', '接続します。8 秒ほどで書き込み待ちが', '終わるので、その間に選びます。']),
        ('自動で再起動する', ['書き込みが終わると、キーボードとして', '再起動します。']),
    ], [('barebandlp_promicro_vial.hex', 'ATmega32U4 のボード用')],
        'うまくいかないときは QMK Toolbox でも書き込める'),
    'fw_flow_rp2040': lambda: flow('Pro Micro 互換・RP2040 の書き込みの流れ', 'rp2040', [
        ('書き込み待ちにする', ['**初めて', 'BOOT ボタンを押したまま USB をつなぐ。'] + BOOT2),
        ('ドライブを確かめる', ['PC に RPI-RP2 という名前の', 'ドライブが現れます。']),
        ('.uf2 をコピーする', ['配布の .uf2 を、RPI-RP2 ドライブに', 'コピーします。専用のソフトは不要です。']),
        ('自動で再起動する', ['ドライブが消え、キーボードとして', '再起動します。']),
    ], [('barebandlp_rp2040_vial.uf2', 'RP2040 のボード用')]),
}

if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else '.'
    for name, fn in FIGS.items():
        open(f'{out}/{name}.svg', 'w', encoding='utf-8').write(fn())
    print('\n'.join(WARN) or 'はみ出しなし')
