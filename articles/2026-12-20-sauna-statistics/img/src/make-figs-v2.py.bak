# 統計の図を作る（スマホで読める大きさ、主役の数字を大きく）。
# 使い方: python3 make-figs.py && node render.js
import csv, os, json
H = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(H, '..', '..', 'data')
BG, GRID, AXIS = '#0e1524', '#24314a', '#8a96ab'
TXT, TXT2 = '#f5f7fa', '#9aa5b8'
ORANGE, BLUE, CTX, ACC = '#e76624', '#338ced', '#34425e', '#ffd54a'
W = 1280

def rows(name):
    with open(os.path.join(DATA, name), encoding='utf-8') as f:
        return list(csv.DictReader(f))

def fmt(n): return f'{n:,}'

def page(title, hero, body, note):
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@500;700;900&display=block" rel="stylesheet">
<style>body{{margin:0;background:{BG};font-family:'Noto Sans JP',sans-serif;color:{TXT}}}
.w{{width:{W}px;box-sizing:border-box;padding:64px 64px 44px;background:radial-gradient(1200px 600px at 85% -10%,#1b2a48 0%,{BG} 60%)}}
h1{{font-size:62px;font-weight:900;margin:0;line-height:1.3;letter-spacing:.01em}}
h1 em,.hero em{{font-style:normal;color:{ACC}}}
.hero{{margin:26px 0 18px;display:flex;align-items:baseline;gap:22px;flex-wrap:wrap}}
.hero b{{font-size:150px;font-weight:900;line-height:1;color:{ACC};letter-spacing:-.02em}}
.hero span{{font-size:38px;font-weight:700;color:{TXT}}}
.hero small{{display:block;font-size:28px;color:{TXT2};font-weight:700;margin-top:6px}}
.pill{{display:inline-block;margin:6px 0 0;padding:14px 26px;border-radius:999px;background:#1a2640;font-size:34px;font-weight:700}}
.pill i{{font-style:normal;color:{ORANGE};font-weight:900}}
.foot{{display:flex;justify-content:space-between;gap:30px;margin-top:26px;font-size:22px;color:{TXT2};font-weight:500;line-height:1.5}}
.foot .by{{white-space:nowrap;font-weight:700;color:{TXT}}}
svg text{{font-family:'Noto Sans JP',sans-serif}}</style></head>
<body><div class="w"><h1>{title}</h1>{hero}{body}<div class="foot"><div>{note}</div><div class="by">Ken.T ｜ THE SAUNA開発者</div></div></div></body></html>'''

def hero(big, label, sub=''):
    return f'<div class="hero"><b>{big}</b><span>{label}{f"<small>{sub}</small>" if sub else ""}</span></div>'

def top_round(x, y, w, h, r=8):
    r = min(r, h / 2)
    return f'M{x},{y+h} V{y+r} Q{x},{y} {x+r},{y} H{x+w-r} Q{x+w},{y} {x+w},{y+r} V{y+h} Z'

figs = {}

# 1. サウナ愛好家の推計人口（合計）
p = [r for r in rows('soken_sauna_population.csv') if r['ヘビー（月4回以上）千人']]
yrs = [r['調査年度'] for r in p]; tt = [int(r['合計 千人']) for r in p]; hv = [int(r['ヘビー（月4回以上）千人']) for r in p]
cw, ch, T, B = 1152, 540, 70, 60
Y = lambda v: T + ch - v / 30000 * ch
slot = cw / len(yrs); bw = 100
s = [f'<svg width="{cw}" height="{T+ch+B}">']
s.append(f'<line x1="0" x2="{cw}" y1="{Y(0)}" y2="{Y(0)}" stroke="{AXIS}" stroke-width="2"/>')
xs = {}
for i, (y, v) in enumerate(zip(yrs, tt)):
    x = slot * i + (slot - bw) / 2; xs[y] = x
    c = BLUE if y == '2019' else ORANGE if y == '2025' else CTX
    s.append(f'<path d="{top_round(x, Y(v), bw, Y(0)-Y(v))}" fill="{c}"/>')
    big = y in ('2019', '2025')
    s.append(f'<text x="{x+bw/2}" y="{Y(v)-16}" fill="{TXT if big else TXT2}" font-size="{40 if big else 26}" font-weight="{900 if big else 700}" text-anchor="middle">{v/10:,.0f}万</text>')
    s.append(f'<text x="{x+bw/2}" y="{Y(0)+44}" fill="{TXT if big else AXIS}" font-size="30" font-weight="{900 if big else 500}" text-anchor="middle">{y}</text>')
# 2019 → 2025 の差
x19, x25 = xs['2019'] + bw / 2, xs['2025'] + bw / 2
y19, y25 = Y(tt[1]), Y(tt[-1])
s.append(f'<line x1="{x19+60}" x2="{x25+30}" y1="{y19}" y2="{y19}" stroke="{ACC}" stroke-width="3" stroke-dasharray="10 8"/>')
s.append(f'<line x1="{x25}" x2="{x25}" y1="{y19}" y2="{y25-62}" stroke="{ACC}" stroke-width="5"/>')
s.append(f'<path d="M{x25-16},{y25-80} L{x25},{y25-56} L{x25+16},{y25-80} Z" fill="{ACC}"/>')
s.append(f'<text x="{x25-30}" y="{(y19+y25)/2+10}" fill="{ACC}" font-size="64" font-weight="900" text-anchor="end">−{(tt[1]-tt[-1])/10:,.0f}万人</text>')
s.append('</svg>')
pill = f'<div class="pill">ただし、月4回以上のヘビー層は <i>254万人</i>（前年度から+35%）</div>'
figs['fig1-sauna-population'] = page('サウナに行く人は<br><em>1,000万人以上</em>減った', '',
    ''.join(s) + pill,
    '年に1回以上サウナに行く人の推計（18〜69歳）。出典：日本サウナ・温冷浴総合研究所「日本のサウナ実態調査2026」')

# 2. 銭湯と「サウナ風呂」（同じ施設数なので1枚に重ねる）
b = rows('mhlw_public_baths_by_type.csv')
b = [r for r in b if int(r['年度']) >= 2010]
bx = [int(r['年度']) for r in b]; sv = [int(r['私営 サウナ風呂']) for r in b]; se = [int(r['一般公衆浴場（銭湯）']) for r in b]
cw, ch, L, T, R = 1152, 520, 96, 30, 250
X = lambda v: L + (v - bx[0]) / (bx[-1] - bx[0]) * (cw - L - R)
Yv = lambda v: T + ch - v / 6000 * ch
s = [f'<svg width="{cw}" height="{T+ch+70}"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ORANGE}" stop-opacity=".55"/><stop offset="1" stop-color="{ORANGE}" stop-opacity="0"/></linearGradient></defs>']
for g in range(0, 6001, 2000):
    s.append(f'<line x1="{L}" x2="{cw-R+20}" y1="{Yv(g)}" y2="{Yv(g)}" stroke="{GRID}" stroke-width="2"/>')
    s.append(f'<text x="{L-16}" y="{Yv(g)+10}" fill="{AXIS}" font-size="28" text-anchor="end">{fmt(g)}</text>')
for yv in (2010, 2015, 2020, 2025):
    s.append(f'<text x="{X(yv)}" y="{T+ch+50}" fill="{AXIS}" font-size="30" text-anchor="middle">{yv}</text>')
pts_s = ' '.join(f'{X(x):.1f},{Yv(y):.1f}' for x, y in zip(bx, sv))
s.append(f'<polygon points="{X(bx[0])},{Yv(0)} {pts_s} {X(bx[-1])},{Yv(0)}" fill="url(#g)"/>')
s.append(f'<polyline points="{" ".join(f"{X(x):.1f},{Yv(y):.1f}" for x, y in zip(bx, se))}" fill="none" stroke="{BLUE}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"/>')
s.append(f'<polyline points="{pts_s}" fill="none" stroke="{ORANGE}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/>')
i20 = bx.index(2020)
for x, y, c in ((bx[-1], se[-1], BLUE), (bx[-1], sv[-1], ORANGE), (2020, sv[i20], ORANGE)):
    s.append(f'<circle cx="{X(x)}" cy="{Yv(y)}" r="12" fill="{c}" stroke="{BG}" stroke-width="4"/>')
ex = X(bx[-1]) + 26
s.append(f'<text x="{ex}" y="{Yv(se[-1])-26}" fill="{TXT}" font-size="30" font-weight="700">銭湯</text><text x="{ex}" y="{Yv(se[-1])+16}" fill="{TXT}" font-size="46" font-weight="900">{fmt(se[-1])}</text>')
s.append(f'<text x="{ex}" y="{Yv(sv[-1])+50}" fill="{TXT}" font-size="30" font-weight="700">サウナ風呂</text><text x="{ex}" y="{Yv(sv[-1])+96}" fill="{TXT}" font-size="46" font-weight="900">{fmt(sv[-1])}</text>')
s.append(f'<text x="{X(2020)}" y="{Yv(sv[i20])+58}" fill="{TXT}" font-size="34" font-weight="900" text-anchor="middle">2020年度 {fmt(sv[i20])}</text>')
s.append(f'<text x="{X(bx[0])+8}" y="{Yv(se[0])-22}" fill="{TXT2}" font-size="30" font-weight="700">銭湯 {fmt(se[0])}</text>')
s.append('</svg>')
figs['fig2-sauna-buro'] = page('銭湯は減り、<em>サウナ風呂</em>は増えている',
    hero('1.6倍', '「サウナ風呂」の施設', '2020年度 1,365 → 2025年度 2,170'), ''.join(s),
    '公衆浴場の許可を受けた施設の数（各年度末）。「サウナ風呂」は許可の区分の1つで、サウナのある施設の全数ではない。2010年度は宮城・福島の一部を含まない。出典：厚生労働省「衛生行政報告例」')

# 3. 公衆浴場の新規の許可と廃止
pb = rows('mhlw_public_baths_by_type.csv'); pb = [r for r in pb if int(r['年度']) >= 2010]
px = [int(r['年度']) for r in pb]; pp = [int(r['営業許可件数（年度中）']) for r in pb]; pc = [int(r['営業廃止件数（年度中）']) for r in pb]
X = lambda v: L + (v - px[0]) / (px[-1] - px[0]) * (cw - L - R)
Yv = lambda v: T + ch - v / 1500 * ch
s = [f'<svg width="{cw}" height="{T+ch+70}">']
for g in range(0, 1501, 500):
    s.append(f'<line x1="{L}" x2="{cw-R+20}" y1="{Yv(g)}" y2="{Yv(g)}" stroke="{GRID}" stroke-width="2"/>')
    s.append(f'<text x="{L-16}" y="{Yv(g)+10}" fill="{AXIS}" font-size="28" text-anchor="end">{fmt(g)}</text>')
for yv in (2010, 2015, 2020, 2025):
    s.append(f'<text x="{X(yv)}" y="{T+ch+50}" fill="{AXIS}" font-size="30" text-anchor="middle">{yv}</text>')
for ys, c in ((pc, BLUE), (pp, ORANGE)):
    s.append(f'<polyline points="{" ".join(f"{X(x):.1f},{Yv(y):.1f}" for x, y in zip(px, ys))}" fill="none" stroke="{c}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/>')
ex = X(px[-1]) + 26
s.append(f'<text x="{ex}" y="{Yv(pc[-1])-22}" fill="{TXT}" font-size="32" font-weight="900">廃止</text>')
s.append(f'<text x="{ex}" y="{Yv(pp[-1])+44}" fill="{TXT}" font-size="32" font-weight="900">新規の許可</text>')
i20 = px.index(2020)
s.append(f'<circle cx="{X(2020)}" cy="{Yv(pp[i20])}" r="12" fill="{ORANGE}" stroke="{BG}" stroke-width="4"/>')
s.append(f'<text x="{X(2020)}" y="{Yv(pp[i20])+56}" fill="{TXT}" font-size="34" font-weight="900" text-anchor="middle">2020年度 {pp[i20]}</text>')
s.append('</svg>')
figs['fig6-permits'] = page('新しく開く浴場が増え<br>閉じる数と<em>ほぼ並んだ</em>',
    hero('651→1,033', '新規の許可（年度中）', '2020年度 → 2023年度。2023年度は廃止1,023件を上回った'), ''.join(s),
    '公衆浴場全体（銭湯、サウナ、スーパー銭湯などを含む）の件数で、サウナだけの数ではない。2020年度の廃止1,219件はその年だけ多い。出典：厚生労働省「衛生行政報告例」')

# 4. 都道府県別 人口10万人あたり
pr = rows('prefecture_saunas.csv')
for r in pr: r['v'] = float(r['人口10万人あたり登録施設数'])
pr.sort(key=lambda r: -r['v'])
tot = sum(int(r['サウナイキタイ登録施設数（2026-12-20取得）']) for r in pr) / sum(int(r['人口 千人（2024年10月1日）']) for r in pr) * 100
pick = pr[:5] + [None] + pr[-5:]
rh, L, cw = 68, 210, 1152; xmax = 56
Xb = lambda v: L + v / xmax * (cw - L - 140)
hgt = rh * len(pick) + 20
s = [f'<svg width="{cw}" height="{hgt}">']
xa = Xb(tot)
s.append(f'<line x1="{xa}" x2="{xa}" y1="0" y2="{8+rh*5+20}" stroke="{TXT2}" stroke-width="3" stroke-dasharray="8 8"/>')
y = 8
for r in pick:
    if r is None:
        s.append(f'<text x="{xa+14}" y="{y+46}" fill="{TXT2}" font-size="30" font-weight="700">全国平均 {tot:.1f}</text>'); y += rh; continue
    top = r['都道府県'] == '山梨県'
    c = ORANGE if top else (BLUE if r in pr[:5] else CTX)
    w = Xb(r['v']) - L
    s.append(f'<text x="{L-20}" y="{y+45}" fill="{TXT}" font-size="{40 if top else 36}" font-weight="{900 if top else 700}" text-anchor="end">{r["都道府県"]}</text>')
    s.append(f'<rect x="{L}" y="{y+10}" width="{w}" height="{rh-22}" rx="8" fill="{c}"/>')
    s.append(f'<text x="{L+w+16}" y="{y+47}" fill="{TXT}" font-size="{44 if top else 36}" font-weight="900">{r["v"]:.1f}</text>')
    y += rh
s.append('</svg>')
figs['fig4-prefecture'] = page('人口あたりのサウナは<br><em>山梨県</em>が飛び抜けている',
    hero('4.6倍', '山梨県は全国平均の', '人口10万人あたり 51.3件（全国平均 11.2件）'), ''.join(s),
    '人口10万人あたりのサウナ施設数（上位5と下位5）。出典：サウナイキタイの都道府県別の施設数（2026年12月20日取得、国内13,924件）、総務省「人口推計」（2024年10月）')

# 5. フィンランド
fi = [r for r in rows('statfi_dwellings_with_sauna.csv') if r['年'] != '2018']
cw, ch, T = 1152, 420, 70
slot = cw / len(fi); bw = 150
Yf = lambda v: T + ch - v / 60 * ch
s = [f'<svg width="{cw}" height="{T+ch+70}"><line x1="0" x2="{cw}" y1="{Yf(0)}" y2="{Yf(0)}" stroke="{AXIS}" stroke-width="2"/>']
for i, r in enumerate(fi):
    v = float(r['割合 %']); x = slot * i + (slot - bw) / 2; last = i == len(fi) - 1
    s.append(f'<path d="{top_round(x, Yf(v), bw, Yf(0)-Yf(v))}" fill="{ORANGE if last else CTX}"/>')
    s.append(f'<text x="{x+bw/2}" y="{Yf(v)-18}" fill="{TXT if last else TXT2}" font-size="{46 if last else 34}" font-weight="900" text-anchor="middle">{v:.1f}%</text>')
    s.append(f'<text x="{x+bw/2}" y="{Yf(0)+50}" fill="{TXT if last else AXIS}" font-size="32" font-weight="{900 if last else 500}" text-anchor="middle">{r["年"]}</text>')
s.append('</svg>')
figs['fig5-finland'] = page('フィンランドでは<br>住まいの<em>半分以上</em>にサウナ',
    hero('54.8%', 'サウナ付きの住戸', '2019年。3,075,628戸のうち1,686,213戸（別荘を除く）'), ''.join(s),
    '出典：Statistics Finland「Dwelling stock and amenities 1960–2019」。別荘や公衆サウナを含めた総数は約330万とされる（thisisFINLAND）')

# 6. THE SAUNA の3つの場所と現実の統計（note は表を表示できないので画像にする）
cards = [('都心', '狭くて家賃が高い<br>サウナ好きが中心', '「サウナ風呂」は5年で', '211→322', '東京。全国で一番増えた'),
         ('地方都市', '街の銭湯を継ぐ<br>常連と家族連れ', '銭湯は30年で', '9,461→2,614', '全国。4分の1ほどに'),
         ('山あい', '家賃が安い<br>口コミとSNSが頼り', '人口10万人あたり', '51.3件', '山梨。全国平均の4.6倍')]
cs = ''.join(f'''<div class="c"><div class="pl">{a}</div><div class="gm"><small>ゲームでは</small>{b}</div>
<div class="st"><small>{c}</small><b>{d}</b><span>{e}</span></div></div>''' for a, b, c, d, e in cards)
css = f'''<style>.cs{{display:flex;flex-direction:column;gap:22px;margin-top:34px}}
.c{{display:grid;grid-template-columns:230px 1fr 400px;align-items:center;gap:24px;background:#16213a;border-radius:22px;padding:30px 34px;border-left:10px solid {ORANGE}}}
.pl{{font-size:54px;font-weight:900}}.gm{{font-size:32px;font-weight:700;line-height:1.45}}.gm small,.st small{{display:block;font-size:24px;color:{TXT2};font-weight:700;margin-bottom:4px}}
.st b{{display:block;font-size:58px;font-weight:900;color:{ACC};line-height:1.15;letter-spacing:-.01em}}.st span{{font-size:26px;color:{TXT};font-weight:700}}</style>'''
figs['fig-places'] = page('「THE SAUNA」の3つの場所を<br><em>現実の統計</em>と比べる', '', css + f'<div class="cs">{cs}</div>',
    '出典：厚生労働省「衛生行政報告例」、サウナイキタイ（2026年12月20日取得）、総務省「人口推計」')

for k, html in figs.items():
    open(os.path.join(H, k + '.html'), 'w', encoding='utf-8').write(html)
json.dump(list(figs) + ['eyecatch'], open(os.path.join(H, 'figs.json'), 'w'))
print('wrote', list(figs))
