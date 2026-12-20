# 統計の図を作る。HTML（SVG）を書き出し、render.js で PNG にする。
# 使い方: python3 make-figs.py && node render.js
import csv, os, json
H = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(H, '..', '..', 'data')
BG, GRID, AXIS = '#0e1524', '#2c3a54', '#96a0b2'
TXT, TXT2 = '#f5f7fa', '#96a0b2'
ORANGE, BLUE, AQUA, CTX = '#e76624', '#338ced', '#00a888', '#4a5875'
W = 1280

def rows(name):
    with open(os.path.join(DATA, name), encoding='utf-8') as f:
        return list(csv.DictReader(f))

def page(title, sub, svg, note, h):
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@500;700;900&display=block" rel="stylesheet">
<style>body{{margin:0;background:{BG};font-family:'Noto Sans JP',sans-serif;color:{TXT}}}
.w{{width:{W}px;box-sizing:border-box;padding:48px 56px 40px}}
h1{{font-size:40px;font-weight:900;margin:0 0 10px;line-height:1.35}}
.sub{{font-size:26px;color:{TXT2};font-weight:700;margin:0 0 20px}}
.note{{font-size:21px;color:{TXT2};font-weight:500;margin-top:8px;line-height:1.5}}
svg text{{font-family:'Noto Sans JP',sans-serif}}</style></head>
<body><div class="w"><h1>{title}</h1><div class="sub">{sub}</div>{svg}<div class="note">{note}</div></div></body></html>'''

def fmt(n): return f'{n:,}'

def man(k):  # 千人 → 万人表記
    return f'{k/10:,.0f}万'

def bar_path(x, y, w, h, r=4):
    # 上だけ角丸
    r = min(r, h)
    return f'M{x},{y+h} V{y+r} Q{x},{y} {x+r},{y} H{x+w-r} Q{x+w},{y} {x+w},{y+r} V{y+h} Z'

figs = {}

# 1. サウナ愛好家の推計人口（積み上げ）
p = [r for r in rows('soken_sauna_population.csv') if r['ヘビー（月4回以上）千人']]
yrs = [r['調査年度'] for r in p]
hv = [int(r['ヘビー（月4回以上）千人']) for r in p]
md = [int(r['ミドル（月1〜3回）千人']) for r in p]
lt = [int(r['ライト（年1回〜2,3か月に1回）千人']) for r in p]
tt = [int(r['合計 千人']) for r in p]
cw, ch, L, T = 1168, 470, 100, 30
ymax = 30000
def Y(v): return T + ch - v / ymax * ch
s = [f'<svg width="{cw}" height="{ch+T+60}">']
for g in range(0, 30001, 10000):
    s.append(f'<line x1="{L}" x2="{cw}" y1="{Y(g)}" y2="{Y(g)}" stroke="{GRID}" stroke-width="1"/>')
    s.append(f'<text x="{L-12}" y="{Y(g)+7}" fill="{AXIS}" font-size="20" text-anchor="end">{f"{g//10:,}万" if g else 0}</text>')
n = len(yrs); slot = (cw - L) / n; bw = 72
for i in range(n):
    x = L + slot * i + (slot - bw) / 2
    base = 0
    for v, c in ((hv[i], ORANGE), (md[i], BLUE), (lt[i], AQUA)):
        y0, y1 = Y(base), Y(base + v)
        top = c == AQUA
        if top: s.append(f'<path d="{bar_path(x, y1, bw, y0-y1-2)}" fill="{c}"/>')
        else: s.append(f'<rect x="{x}" y="{y1}" width="{bw}" height="{y0-y1-2}" fill="{c}"/>')
        base += v
    s.append(f'<text x="{x+bw/2}" y="{Y(tt[i])-12}" fill="{TXT}" font-size="24" font-weight="700" text-anchor="middle">{man(tt[i])}</text>')
    s.append(f'<text x="{x+bw/2}" y="{(Y(hv[i])+Y(0))/2+7}" fill="{TXT}" font-size="20" font-weight="700" text-anchor="middle">{man(hv[i])}</text>')
    s.append(f'<text x="{x+bw/2}" y="{T+ch+36}" fill="{AXIS}" font-size="22" text-anchor="middle">{yrs[i]}</text>')
s.append('</svg>')
leg = f'''<div style="display:flex;gap:28px;font-size:22px;font-weight:700;margin:-4px 0 6px 100px;color:{TXT}">
<span><span style="display:inline-block;width:18px;height:18px;border-radius:3px;background:{ORANGE};vertical-align:-2px"></span> ヘビー（月4回以上）</span>
<span><span style="display:inline-block;width:18px;height:18px;border-radius:3px;background:{BLUE};vertical-align:-2px"></span> ミドル（月1〜3回）</span>
<span><span style="display:inline-block;width:18px;height:18px;border-radius:3px;background:{AQUA};vertical-align:-2px"></span> ライト（年1回〜2、3か月に1回）</span></div>'''
figs['fig1-sauna-population'] = (page('サウナに行く人は、2019年度から1,000万人以上減った',
    'サウナ愛好家の推計人口（18〜69歳）。棒の上は合計、オレンジの中はヘビーサウナー',
    leg + ''.join(s), '出典：日本サウナ・温冷浴総合研究所「日本のサウナ実態調査2026」（全国1万人のインターネット調査を人口推計でウエイトバック）', 760))

# 2. 公衆浴場の「サウナ風呂」（私営）の推移
b = rows('mhlw_public_baths_by_type.csv')
by = [int(r['年度']) for r in b]; sv = [int(r['私営 サウナ風呂']) for r in b]; se = [int(r['一般公衆浴場（銭湯）']) for r in b]
def line_chart(xs, ys, color, ymax, step, marks, unit='', ch=440):
    cw, L, T = 1168, 90, 40
    X = lambda v: L + (v - xs[0]) / (xs[-1] - xs[0]) * (cw - L - 40)
    Yv = lambda v: T + ch - v / ymax * ch
    s = [f'<svg width="{cw}" height="{ch+T+56}">']
    for g in range(0, ymax + 1, step):
        s.append(f'<line x1="{L}" x2="{cw-20}" y1="{Yv(g)}" y2="{Yv(g)}" stroke="{GRID}"/>')
        s.append(f'<text x="{L-12}" y="{Yv(g)+7}" fill="{AXIS}" font-size="20" text-anchor="end">{fmt(g)}</text>')
    for yv in range(2000 if xs[0] <= 2000 else xs[0], xs[-1] + 1, 5):
        s.append(f'<text x="{X(yv)}" y="{T+ch+36}" fill="{AXIS}" font-size="22" text-anchor="middle">{yv}</text>')
    pts = ' '.join(f'{X(x):.1f},{Yv(y):.1f}' for x, y in zip(xs, ys))
    s.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="4" stroke-linejoin="round"/>')
    for x, y, lab, anchor, dy in marks:
        s.append(f'<circle cx="{X(x)}" cy="{Yv(y)}" r="8" fill="{color}" stroke="{BG}" stroke-width="3"/>')
        s.append(f'<text x="{X(x)}" y="{Yv(y)+dy}" fill="{TXT}" font-size="26" font-weight="900" text-anchor="{anchor}">{lab}</text>')
    s.append('</svg>')
    return ''.join(s)
svg = line_chart(by, sv, ORANGE, 3000, 1000, [
    (1996, 2920, '1996年 2,920', 'start', -18), (2020, 1365, '2020年度 1,365', 'middle', 44), (2025, 2170, '2025年度 2,170', 'end', -20)])
figs['fig2-sauna-buro'] = (page('「サウナ風呂」の許可施設は、2020年度から5年で1.6倍に',
    '公衆浴場のうち、私営の「サウナ風呂」の数（各年度末）', svg,
    '出典：厚生労働省「衛生行政報告例」（e-Stat）。1996年は暦年末。2010年度は宮城・福島の一部を含まない。<br>スーパー銭湯やホテルのサウナは「その他」などに入るため、サウナのある施設の全数ではない', 760))

svg = line_chart(by, se, BLUE, 10000, 2500, [
    (1996, 9461, '1996年 9,461', 'start', -18), (2025, 2614, '2025年度 2,614', 'end', 46)])
figs['fig3-sento'] = (page('銭湯は30年で4分の1ほどに減った',
    '一般公衆浴場（いわゆる銭湯。公営と私営の合計）の数', svg,
    '出典：厚生労働省「衛生行政報告例」（e-Stat）。2006年以前は「普通浴場」の数。1996年は暦年末', 740))

# 4. 都道府県別 人口10万人あたりの登録施設数
pr = rows('prefecture_saunas.csv')
for r in pr: r['v'] = float(r['人口10万人あたり登録施設数'])
pr.sort(key=lambda r: -r['v'])
pick = pr[:10] + [None] + pr[-5:]
tot_fac = sum(int(r['サウナイキタイ登録施設数（2026-12-20取得）']) for r in pr)
tot_pop = sum(int(r['人口 千人（2024年10月1日）']) for r in pr)
avg = tot_fac / tot_pop * 100
rh, L, cw = 40, 150, 1168; xmax = 55
xa_pre = True
Xb = lambda v: L + v / xmax * (cw - L - 120)
hgt = rh * len(pick) + 16
s = [f'<svg width="{cw}" height="{hgt}">']
xa = Xb(avg)
s.append(f'<line x1="{xa}" x2="{xa}" y1="4" y2="{rh*10+10}" stroke="{TXT2}" stroke-width="2" stroke-dasharray="6 6"/>')
y = 10
for r in pick:
    if r is None:
        s.append(f'<text x="{L-16}" y="{y+26}" fill="{AXIS}" font-size="22" text-anchor="end">⋮</text>'); y += rh; continue
    c = ORANGE if r['都道府県'] == '山梨県' else BLUE
    s.append(f'<text x="{L-16}" y="{y+27}" fill="{TXT}" font-size="24" font-weight="700" text-anchor="end">{r["都道府県"]}</text>')
    w = Xb(r['v']) - L
    s.append(f'<path d="M{L},{y+6} H{L+w-4} Q{L+w},{y+6} {L+w},{y+10} V{y+rh-12} Q{L+w},{y+rh-8} {L+w-4},{y+rh-8} H{L} Z" fill="{c}"/>')
    s.append(f'<text x="{L+w+12}" y="{y+27}" fill="{TXT}" font-size="22" font-weight="700" stroke="{BG}" stroke-width="8" paint-order="stroke">{r["v"]:.1f}<tspan fill="{TXT2}" font-size="18" font-weight="500">（{r["サウナイキタイ登録施設数（2026-12-20取得）"]}件）</tspan></text>')
    y += rh
s.append(f'<text x="{xa+10}" y="{rh*10+36}" fill="{TXT2}" font-size="20" font-weight="700">全国 {avg:.1f}</text>')
s.append('</svg>')
figs['fig4-prefecture'] = (page('人口あたりで見ると、山梨県が飛び抜けている',
    '人口10万人あたりのサウナ施設数（上位10と下位5）。かっこ内は登録施設数', ''.join(s),
    f'出典：サウナイキタイの都道府県別の施設数（2026年12月20日に取得、国内{tot_fac:,}件）、総務省「人口推計」（2024年10月）', 60 + 48 + 100 + hgt + 90))

# 5. フィンランドのサウナ付き住戸の割合
fi = rows('statfi_dwellings_with_sauna.csv')
fi = [r for r in fi if r['年'] != '2018']
cw, ch, L, T = 1168, 400, 40, 50
slot = (cw - L) / len(fi); bw = 120
s = [f'<svg width="{cw}" height="{ch+T+60}">']
Yf = lambda v: T + ch - v / 60 * ch
s.append(f'<line x1="{L}" x2="{cw}" y1="{Yf(0)}" y2="{Yf(0)}" stroke="{AXIS}"/>')
for i, r in enumerate(fi):
    v = float(r['割合 %']); x = L + slot * i + (slot - bw) / 2
    c = ORANGE if i == len(fi) - 1 else BLUE
    s.append(f'<path d="{bar_path(x, Yf(v), bw, Yf(0)-Yf(v))}" fill="{c}"/>')
    s.append(f'<text x="{x+bw/2}" y="{Yf(v)-14}" fill="{TXT}" font-size="30" font-weight="900" text-anchor="middle">{v:.1f}%</text>')
    s.append(f'<text x="{x+bw/2}" y="{Yf(0)+38}" fill="{AXIS}" font-size="24" text-anchor="middle">{r["年"]}</text>')
s.append('</svg>')
figs['fig5-finland'] = (page('フィンランドでは、住まいの半分以上にサウナがある',
    'サウナ付きの住戸の割合（別荘を除く）。2019年は 3,075,628戸のうち 1,686,213戸', ''.join(s),
    '出典：Statistics Finland「Dwelling stock and amenities 1960–2019」。別荘や公衆サウナを含めた総数は約330万とされる（thisisFINLAND）', 760))

# 6. 公衆浴場の営業許可と廃止（年度中）
pb = [r for r in b if int(r['年度']) >= 2010]
px = [int(r['年度']) for r in pb]; pp = [int(r['営業許可件数（年度中）']) for r in pb]; pc = [int(r['営業廃止件数（年度中）']) for r in pb]
cw, ch, L, T = 1168, 420, 90, 40
X = lambda v: L + (v - px[0]) / (px[-1] - px[0]) * (cw - L - 150)
Yv = lambda v: T + ch - v / 1500 * ch
s = [f'<svg width="{cw}" height="{ch+T+56}">']
for g in range(0, 1501, 500):
    s.append(f'<line x1="{L}" x2="{cw-130}" y1="{Yv(g)}" y2="{Yv(g)}" stroke="{GRID}"/>')
    s.append(f'<text x="{L-12}" y="{Yv(g)+7}" fill="{AXIS}" font-size="20" text-anchor="end">{fmt(g)}</text>')
for yv in range(2010, 2026, 5):
    s.append(f'<text x="{X(yv)}" y="{T+ch+36}" fill="{AXIS}" font-size="22" text-anchor="middle">{yv}</text>')
for ys, c, lab in ((pc, BLUE, '廃止'), (pp, ORANGE, '新規の許可')):
    pts = ' '.join(f'{X(x):.1f},{Yv(y):.1f}' for x, y in zip(px, ys))
    s.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>')
    dy = 8 if lab == '廃止' else 8
    s.append(f'<text x="{X(px[-1])+14}" y="{Yv(ys[-1])+(-6 if lab=="廃止" else 22)}" fill="{TXT}" font-size="24" font-weight="900">{lab}</text>')
def dot(x, y, c, lab, dy, anchor='middle'):
    s.append(f'<circle cx="{X(x)}" cy="{Yv(y)}" r="8" fill="{c}" stroke="{BG}" stroke-width="3"/>')
    s.append(f'<text x="{X(x)}" y="{Yv(y)+dy}" fill="{TXT}" font-size="24" font-weight="900" text-anchor="{anchor}" stroke="{BG}" stroke-width="8" paint-order="stroke">{lab}</text>')
i20 = px.index(2020); i23 = px.index(2023)
dot(2020, pc[i20], BLUE, f'{fmt(pc[i20])}', -20)
dot(2020, pp[i20], ORANGE, f'{fmt(pp[i20])}', 40)
s.append(f'<line x1="{X(2023)}" x2="{X(2023)}" y1="{Yv(pp[i23])-12}" y2="{Yv(1420)}" stroke="{TXT2}" stroke-width="2"/>')
dot(2023, pp[i23], ORANGE, f'2023年度 許可 {fmt(pp[i23])} ＞ 廃止 {fmt(pc[i23])}', Yv(1420)-Yv(pp[i23])-10, 'end')
s.append('</svg>')
figs['fig6-permits'] = (page('新しく開く浴場が増え、閉じる数とほぼ並んだ',
    '公衆浴場の新規の営業許可と廃止の件数（年度中）。2020年度の廃止1,219件は、その年だけ多い', ''.join(s),
    '出典：厚生労働省「衛生行政報告例」（e-Stat）。銭湯、サウナ、スーパー銭湯などを含む公衆浴場全体の件数で、サウナだけの数ではない。<br>2010年度は宮城・福島の一部を含まない', 760))

# 7. THE SAUNA の3つの場所と現実の統計（note は表を表示できないので画像にする）
rows3 = [('都心', '狭くて家賃が高い<br>サウナ好きが中心', '東京は人口10万人あたり6.9件<br>「サウナ風呂」は5年で211→322'),
         ('地方都市', '街の銭湯を継ぐ<br>常連と家族連れ', '銭湯は30年で<br>9,461→2,614'),
         ('山あい', '家賃が安い<br>口コミとSNSが頼り', '人口10万人あたり<br>山梨51.3件、長野29.9件')]
tr = ''.join(f'<tr><td class="a">{a}</td><td>{b}</td><td class="c">{c}</td></tr>' for a, b, c in rows3)
tbl = f"""<style>table{{width:100%;border-collapse:collapse;font-size:28px}}th{{text-align:left;color:{TXT2};font-size:24px;font-weight:700;padding:0 20px 14px;border-bottom:2px solid {TXT2}}}
td{{padding:22px 20px;border-bottom:2px solid {GRID};font-weight:700;line-height:1.45;vertical-align:middle}}td.a{{font-size:34px;font-weight:900;white-space:nowrap}}td.c{{color:#ffd54a}}</style>
<table><tr><th>場所</th><th>ゲームでは</th><th style="color:#ffd54a">現実の統計</th></tr>{tr}</table>"""
figs['fig-places'] = (page('「THE SAUNA」の3つの場所と、現実の統計', '店を開く場所を最初に3つから選ぶ', tbl,
    '出典：厚生労働省「衛生行政報告例」、サウナイキタイ（2026年12月20日取得）、総務省「人口推計」', 700))

for k, (html, ) in ((k, (v,)) for k, v in figs.items()):
    open(os.path.join(H, k + '.html'), 'w', encoding='utf-8').write(html)
json.dump(list(figs), open(os.path.join(H, 'figs.json'), 'w'))
print('wrote', list(figs))
