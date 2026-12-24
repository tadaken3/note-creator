# 統計の図を作る（サウナ室ふうのインフォグラフィック）。
# 板張りの背景、温度計、ひな壇の板、ロッカーの木札をモチーフにする。
# 使い方: python3 make-figs.py && node render.js
import csv, os, json
H = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(H, '..', '..', 'data')
BG = '#1c120c'                      # サウナ室の暗い板
CREAM, CREAM2 = '#fbf1e2', '#cdb79b'  # 文字
HEAT, HEAT_HI, COLD = '#f0642a', '#ff8a3d', '#3d9ef0'
EMBER_DIM = '#6e3a24'               # 文脈の水銀
WOOD_LT, WOOD_DK = '#b98b5a', '#5c4030'
GOLD = '#ffcf5a'                    # 主役の数字
GRID = 'rgba(251,241,226,.12)'
W = 1280

def rows(name):
    with open(os.path.join(DATA, name), encoding='utf-8') as f:
        return list(csv.DictReader(f))

def fmt(n): return f'{n:,}'

GRAIN = ("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='900'>"
         "<filter id='f'><feTurbulence type='fractalNoise' baseFrequency='0.9 0.012' numOctaves='3' seed='4'/>"
         "<feColorMatrix values='0 0 0 0 0.10  0 0 0 0 0.06  0 0 0 0 0.03  0 0 0 0.55 0'/></filter>"
         "<rect width='100%25' height='100%25' filter='url(%23f)'/></svg>")

def page(no, title, hero, body, note):
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Noto+Sans+JP:wght@500;700;900&display=block" rel="stylesheet">
<style>body{{margin:0;background:{BG};font-family:'Noto Sans JP',sans-serif;color:{CREAM}}}
.w{{width:{W}px;box-sizing:border-box;padding:56px 64px 40px;position:relative;overflow:hidden;
background:
 radial-gradient(900px 420px at 50% -6%,rgba(255,236,210,.20),transparent 70%),
 radial-gradient(1000px 520px at 50% 112%,rgba(240,100,42,.30),transparent 70%),
 url("{GRAIN}"),
 repeating-linear-gradient(90deg,#2a1b12 0 158px,#140c08 158px 160px),
 {BG};}}
.steam{{position:absolute;top:-40px;width:360px;height:220px;border-radius:50%;background:rgba(255,245,230,.07);filter:blur(30px)}}
.tag{{display:inline-flex;align-items:center;gap:14px;background:linear-gradient(#d9b27c,#c39560);color:#3b2414;font-family:'Dela Gothic One';font-size:26px;padding:10px 22px 10px 16px;border-radius:10px;box-shadow:0 4px 0 #7d5634}}
.tag i{{width:16px;height:16px;border-radius:50%;background:#3b2414;display:inline-block}}
h1{{font-family:'Dela Gothic One';font-weight:400;font-size:64px;margin:22px 0 0;line-height:1.28;text-shadow:0 2px 0 #000}}
h1 em,.hero em{{font-style:normal;color:{GOLD}}}
.hero{{margin:20px 0 10px;display:flex;align-items:baseline;gap:22px;flex-wrap:wrap}}
.hero b{{font-family:'Dela Gothic One';font-weight:400;font-size:150px;line-height:1;color:{GOLD};text-shadow:0 0 40px rgba(255,140,60,.55)}}
.hero span{{font-size:38px;font-weight:900}}
.hero small{{display:block;font-size:28px;color:{CREAM2};font-weight:700;margin-top:6px}}
.pill{{display:inline-block;margin-top:8px;padding:14px 28px;border-radius:999px;background:rgba(20,12,8,.75);border:2px solid #5a3b26;font-size:34px;font-weight:700}}
.pill i{{font-style:normal;color:{HEAT_HI};font-weight:900}}
.foot{{display:flex;justify-content:space-between;gap:30px;margin-top:24px;font-size:22px;color:{CREAM2};font-weight:500;line-height:1.5}}
.foot .by{{white-space:nowrap;font-weight:700;color:{CREAM}}}
svg text{{font-family:'Noto Sans JP',sans-serif}} svg .d{{font-family:'Dela Gothic One'}}</style></head>
<body><div class="w"><div class="steam" style="left:80px"></div><div class="steam" style="left:760px;top:-70px"></div>
<div class="tag"><i></i>サウナの統計 {no}</div><h1>{title}</h1>{hero}{body}
<div class="foot"><div>{note}</div><div class="by">Ken.T ｜ THE SAUNA開発者</div></div></div></body></html>'''

def hero(big, label, sub=''):
    return f'<div class="hero"><b>{big}</b><span>{label}{f"<small>{sub}</small>" if sub else ""}</span></div>'

DEFS = f'''<defs>
<linearGradient id="merc" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#d8341c"/><stop offset="1" stop-color="{HEAT_HI}"/></linearGradient>
<linearGradient id="heatA" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{HEAT}" stop-opacity=".6"/><stop offset="1" stop-color="{HEAT}" stop-opacity="0"/></linearGradient>
<linearGradient id="ember" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#d8341c"/><stop offset="1" stop-color="{HEAT_HI}"/></linearGradient>
<filter id="glow" x="-30%" y="-80%" width="160%" height="260%"><feGaussianBlur stdDeviation="9" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="wood" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="0.006 0.35" numOctaves="2" seed="7" result="n"/>
<feColorMatrix in="n" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 .35 0" result="g"/><feComposite in="g" in2="SourceGraphic" operator="in" result="gg"/>
<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="gg"/></feMerge></filter></defs>'''

def steam_icon(x, y, c=CREAM, s=1.0):
    p = []
    for dx in (-14, 0, 14):
        p.append(f'<path d="M{x+dx*s},{y} c{-8*s},{-10*s} {8*s},{-18*s} 0,{-28*s} c{-8*s},{-10*s} {8*s},{-18*s} 0,{-28*s}" fill="none" stroke="{c}" stroke-width="{4*s}" stroke-linecap="round" opacity=".85"/>')
    return ''.join(p)

def wave_icon(x, y, c=COLD):
    return ''.join(f'<path d="M{x-24},{y+i*12} q6,-8 12,0 t12,0 t12,0 t12,0" fill="none" stroke="{c}" stroke-width="4" stroke-linecap="round"/>' for i in range(2))

figs = {}

# 01 サウナ愛好家の推計人口（温度計）
p = [r for r in rows('soken_sauna_population.csv') if r['ヘビー（月4回以上）千人']]
yrs = [r['調査年度'] for r in p]; tt = [int(r['合計 千人']) for r in p]
cw, T, tube_h, B = 1152, 80, 470, 70
slot = cw / len(yrs); tw, br = 46, 40
base = T + tube_h            # 管の下端（球の上）
Y = lambda v: base - v / 30000 * (tube_h - 20)
s = [f'<svg width="{cw}" height="{base+br*2+B}">{DEFS}']
cx = {}
for i, (y, v) in enumerate(zip(yrs, tt)):
    x = slot * i + slot / 2; cx[y] = x
    hi = y in ('2019', '2025')
    fill = 'url(#merc)' if hi else EMBER_DIM
    s.append(f'<rect x="{x-tw/2}" y="{T}" width="{tw}" height="{tube_h+10}" rx="{tw/2}" fill="rgba(20,12,8,.85)" stroke="{CREAM2 if hi else "#6a5040"}" stroke-width="4"/>')
    s.append(f'<circle cx="{x}" cy="{base+br-6}" r="{br}" fill="rgba(20,12,8,.85)" stroke="{CREAM2 if hi else "#6a5040"}" stroke-width="4"/>')
    s.append(f'<rect x="{x-tw/2+9}" y="{Y(v)}" width="{tw-18}" height="{base-Y(v)+10}" rx="{(tw-18)/2}" fill="{fill}" {"filter=\"url(#glow)\"" if hi else ""}/>')
    s.append(f'<circle cx="{x}" cy="{base+br-6}" r="{br-10}" fill="{fill if hi else EMBER_DIM}"/>')
    for k in range(1, 6):
        yy = T + 30 + k * (tube_h - 40) / 6
        s.append(f'<line x1="{x+tw/2+2}" x2="{x+tw/2+12}" y1="{yy}" y2="{yy}" stroke="#6a5040" stroke-width="3"/>')
    s.append(f'<text x="{x}" y="{Y(v)-18}" fill="{CREAM if hi else CREAM2}" font-size="{38 if hi else 25}" font-weight="900" text-anchor="middle" stroke="#1c120c" stroke-width="8" stroke-linejoin="round" paint-order="stroke">{v/10:,.0f}万</text>')
    s.append(f'<text x="{x}" y="{base+br*2+48}" fill="{CREAM if hi else CREAM2}" font-size="30" font-weight="{900 if hi else 500}" text-anchor="middle">{y}</text>')
x19, x25 = cx['2019'], cx['2025']; y19, y25 = Y(tt[1]), Y(tt[-1])
s.append(f'<line x1="{x19+40}" x2="{x25+20}" y1="{y19}" y2="{y19}" stroke="{GOLD}" stroke-width="3" stroke-dasharray="10 8"/>')
s.append(f'<line x1="{x25}" x2="{x25}" y1="{y19+4}" y2="{y25-70}" stroke="{GOLD}" stroke-width="5"/>')
s.append(f'<path d="M{x25-16},{y25-86} L{x25},{y25-60} L{x25+16},{y25-86} Z" fill="{GOLD}"/>')
s.append(f'<text class="d" x="{x25-34}" y="{(y19+y25)/2+14}" fill="{GOLD}" font-size="66" text-anchor="end" filter="url(#glow)">−{(tt[1]-tt[-1])/10:,.0f}万人</text>')
s.append('</svg>')
figs['fig1-sauna-population'] = page('01', 'サウナに行く人は<br><em>1,000万人以上</em>減った', '',
    ''.join(s) + '<div class="pill">ただし、月4回以上のヘビー層は <i>254万人</i>（前年度から+35%）</div>',
    '年に1回以上サウナに行く人の推計（18〜69歳）。出典：日本サウナ・温冷浴総合研究所「日本のサウナ実態調査2026」')

# 02 銭湯（お湯＝青）と「サウナ風呂」（熱＝オレンジ）
b = [r for r in rows('mhlw_public_baths_by_type.csv') if int(r['年度']) >= 2010]
bx = [int(r['年度']) for r in b]; sv = [int(r['私営 サウナ風呂']) for r in b]; se = [int(r['一般公衆浴場（銭湯）']) for r in b]
def line_frame(xs, ymax, step, R=260, ch=520):
    cw, L, T = 1152, 96, 40
    X = lambda v: L + (v - xs[0]) / (xs[-1] - xs[0]) * (cw - L - R)
    Yv = lambda v: T + ch - v / ymax * ch
    s = [f'<svg width="{cw}" height="{T+ch+70}">{DEFS}']
    for g in range(0, ymax + 1, step):
        s.append(f'<line x1="{L}" x2="{cw-R+20}" y1="{Yv(g)}" y2="{Yv(g)}" stroke="{GRID}" stroke-width="2"/>')
        s.append(f'<text x="{L-16}" y="{Yv(g)+10}" fill="{CREAM2}" font-size="28" text-anchor="end">{fmt(g)}</text>')
    for yv in (2010, 2015, 2020, 2025):
        s.append(f'<text x="{X(yv)}" y="{T+ch+50}" fill="{CREAM2}" font-size="30" text-anchor="middle">{yv}</text>')
    return s, X, Yv
s, X, Yv = line_frame(bx, 6000, 2000)
pts_s = ' '.join(f'{X(x):.1f},{Yv(y):.1f}' for x, y in zip(bx, sv))
s.append(f'<polygon points="{X(bx[0])},{Yv(0)} {pts_s} {X(bx[-1])},{Yv(0)}" fill="url(#heatA)"/>')
s.append(f'<polyline points="{" ".join(f"{X(x):.1f},{Yv(y):.1f}" for x, y in zip(bx, se))}" fill="none" stroke="{COLD}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/>')
s.append(f'<polyline points="{pts_s}" fill="none" stroke="{HEAT}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round" filter="url(#glow)"/>')
i20 = bx.index(2020)
for x, y, c in ((bx[-1], se[-1], COLD), (bx[-1], sv[-1], HEAT), (2020, sv[i20], HEAT)):
    s.append(f'<circle cx="{X(x)}" cy="{Yv(y)}" r="13" fill="{c}" stroke="{BG}" stroke-width="4"/>')
ex = X(bx[-1]) + 30
s.append(wave_icon(ex + 26, Yv(se[-1]) - 86))
s.append(f'<text x="{ex}" y="{Yv(se[-1])-24}" fill="{CREAM}" font-size="30" font-weight="700">銭湯</text><text class="d" x="{ex}" y="{Yv(se[-1])+20}" fill="{CREAM}" font-size="46">{fmt(se[-1])}</text>')
s.append(f'<text x="{ex}" y="{Yv(sv[-1])+52}" fill="{CREAM}" font-size="30" font-weight="700">サウナ風呂</text><text class="d" x="{ex}" y="{Yv(sv[-1])+100}" fill="{HEAT_HI}" font-size="46">{fmt(sv[-1])}</text>')
s.append(f'<text x="{X(2020)}" y="{Yv(sv[i20])+60}" fill="{CREAM}" font-size="34" font-weight="900" text-anchor="middle">2020年度 {fmt(sv[i20])}</text>')
s.append(f'<text x="{X(bx[0])+8}" y="{Yv(se[0])-24}" fill="{CREAM2}" font-size="30" font-weight="700">銭湯 {fmt(se[0])}</text>')
s.append('</svg>')
figs['fig2-sauna-buro'] = page('02', '銭湯は減り<br><em>サウナ風呂</em>は増えている',
    hero('1.6倍', '「サウナ風呂」の施設', '2020年度 1,365 → 2025年度 2,170'), ''.join(s),
    '公衆浴場の許可を受けた施設の数（各年度末）。「サウナ風呂」は許可の区分の1つで、サウナのある施設の全数ではない。2010年度は宮城・福島の一部を含まない。出典：厚生労働省「衛生行政報告例」')

# 許可と廃止
pb = [r for r in rows('mhlw_public_baths_by_type.csv') if int(r['年度']) >= 2010]
px = [int(r['年度']) for r in pb]; pp = [int(r['営業許可件数（年度中）']) for r in pb]; pc = [int(r['営業廃止件数（年度中）']) for r in pb]
s, X, Yv = line_frame(px, 1500, 500)
s.append(f'<polyline points="{" ".join(f"{X(x):.1f},{Yv(y):.1f}" for x, y in zip(px, pc))}" fill="none" stroke="{COLD}" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"/>')
s.append(f'<polyline points="{" ".join(f"{X(x):.1f},{Yv(y):.1f}" for x, y in zip(px, pp))}" fill="none" stroke="{HEAT}" stroke-width="9" stroke-linejoin="round" stroke-linecap="round" filter="url(#glow)"/>')
ex = X(px[-1]) + 30
s.append(f'<text x="{ex}" y="{Yv(pc[-1])-22}" fill="{CREAM}" font-size="32" font-weight="900">廃止</text>')
s.append(f'<text x="{ex}" y="{Yv(pp[-1])+46}" fill="{HEAT_HI}" font-size="32" font-weight="900">新規の許可</text>')
i20 = px.index(2020)
s.append(f'<circle cx="{X(2020)}" cy="{Yv(pp[i20])}" r="13" fill="{HEAT}" stroke="{BG}" stroke-width="4"/>')
s.append(f'<text x="{X(2020)}" y="{Yv(pp[i20])+58}" fill="{CREAM}" font-size="34" font-weight="900" text-anchor="middle">2020年度 {pp[i20]}</text>')
s.append('</svg>')
figs['fig6-permits'] = page('03', '新しく開く浴場が増え<br>閉じる数と<em>ほぼ並んだ</em>',
    hero('651→1,033', '新規の許可（年度中）', '2020年度 → 2023年度。2023年度は廃止1,023件を上回った'), ''.join(s),
    '公衆浴場全体（銭湯、サウナ、スーパー銭湯などを含む）の件数で、サウナだけの数ではない。2020年度の廃止1,219件はその年だけ多い。出典：厚生労働省「衛生行政報告例」')

# 04 都道府県（サウナのひな壇の板）
pr = rows('prefecture_saunas.csv')
for r in pr: r['v'] = float(r['人口10万人あたり登録施設数'])
pr.sort(key=lambda r: -r['v'])
avg = sum(int(r['サウナイキタイ登録施設数（2026-12-20取得）']) for r in pr) / sum(int(r['人口 千人（2024年10月1日）']) for r in pr) * 100
pick = pr[:5] + [None] + pr[-5:]
rh, L, cw = 70, 210, 1152; xmax = 56
Xb = lambda v: L + v / xmax * (cw - L - 140)
hgt = rh * len(pick) + 20
s = [f'<svg width="{cw}" height="{hgt}">{DEFS}']
xa = Xb(avg)
s.append(f'<line x1="{xa}" x2="{xa}" y1="0" y2="{8+rh*5+20}" stroke="{CREAM2}" stroke-width="3" stroke-dasharray="8 8"/>')
y = 8
for r in pick:
    if r is None:
        s.append(f'<text x="{xa+14}" y="{y+46}" fill="{CREAM2}" font-size="30" font-weight="700">全国平均 {avg:.1f}</text>'); y += rh; continue
    top = r['都道府県'] == '山梨県'; upper = r in pr[:5]
    w = Xb(r['v']) - L
    fill = 'url(#ember)' if top else (WOOD_LT if upper else WOOD_DK)
    s.append(f'<text x="{L-20}" y="{y+46}" fill="{CREAM}" font-size="{40 if top else 36}" font-weight="{900 if top else 700}" text-anchor="end">{r["都道府県"]}</text>')
    s.append(f'<rect x="{L}" y="{y+10}" width="{w}" height="{rh-22}" rx="6" fill="{fill}" filter="url(#{"glow" if top else "wood"})"/>')
    s.append(f'<rect x="{L}" y="{y+rh-14}" width="{w}" height="5" rx="2" fill="rgba(0,0,0,.45)"/>')
    s.append(f'<text class="d" x="{L+w+16}" y="{y+50}" fill="{GOLD if top else CREAM}" font-size="{46 if top else 36}">{r["v"]:.1f}</text>')
    if top:
        s.append(steam_icon(L + w - 40, y + 4, CREAM, .7))
    y += rh
s.append('</svg>')
figs['fig4-prefecture'] = page('04', '人口あたりのサウナは<br><em>山梨県</em>が飛び抜けている',
    hero('4.6倍', '山梨県は全国平均の', '人口10万人あたり 51.3件（全国平均 11.2件）'), ''.join(s),
    '人口10万人あたりのサウナ施設数（上位5と下位5）。出典：サウナイキタイの都道府県別の施設数（2026年12月20日取得、国内13,924件）、総務省「人口推計」（2024年10月）')

# 05 フィンランド（温度計）
fi = [r for r in rows('statfi_dwellings_with_sauna.csv') if r['年'] != '2018']
cw, T, tube_h = 1152, 70, 380
slot = cw / len(fi); tw, br = 54, 46
base = T + tube_h
Yf = lambda v: base - v / 60 * (tube_h - 20)
s = [f'<svg width="{cw}" height="{base+br*2+70}">{DEFS}']
for i, r in enumerate(fi):
    v = float(r['割合 %']); x = slot * i + slot / 2; last = i == len(fi) - 1
    fill = 'url(#merc)' if last else EMBER_DIM
    st = CREAM2 if last else '#6a5040'
    s.append(f'<rect x="{x-tw/2}" y="{T}" width="{tw}" height="{tube_h+10}" rx="{tw/2}" fill="rgba(20,12,8,.85)" stroke="{st}" stroke-width="4"/>')
    s.append(f'<circle cx="{x}" cy="{base+br-6}" r="{br}" fill="rgba(20,12,8,.85)" stroke="{st}" stroke-width="4"/>')
    s.append(f'<rect x="{x-tw/2+10}" y="{Yf(v)}" width="{tw-20}" height="{base-Yf(v)+10}" rx="{(tw-20)/2}" fill="{fill}" {"filter=\"url(#glow)\"" if last else ""}/>')
    s.append(f'<circle cx="{x}" cy="{base+br-6}" r="{br-11}" fill="{fill}"/>')
    s.append(f'<text class="d" x="{x}" y="{Yf(v)-20}" fill="{GOLD if last else CREAM2}" font-size="{44 if last else 32}" text-anchor="middle" stroke="#1c120c" stroke-width="8" stroke-linejoin="round" paint-order="stroke">{v:.1f}%</text>')
    s.append(f'<text x="{x}" y="{base+br*2+50}" fill="{CREAM if last else CREAM2}" font-size="32" font-weight="{900 if last else 500}" text-anchor="middle">{r["年"]}</text>')
s.append('</svg>')
figs['fig5-finland'] = page('05', 'フィンランドでは<br>住まいの<em>半分以上</em>にサウナ',
    hero('54.8%', 'サウナ付きの住戸', '2019年。3,075,628戸のうち1,686,213戸（別荘を除く）'), ''.join(s),
    '出典：Statistics Finland「Dwelling stock and amenities 1960–2019」。別荘や公衆サウナを含めた総数は約330万とされる（thisisFINLAND）')

# 06 THE SAUNA の3つの場所（ロッカーの木札）
cards = [('都心', '狭くて家賃が高い<br>サウナ好きが中心', '「サウナ風呂」は5年で', '211→322', '東京。全国で一番増えた', '01'),
         ('地方都市', '街の銭湯を継ぐ<br>常連と家族連れ', '銭湯は30年で', '9,461→2,614', '全国。4分の1ほどに', '02'),
         ('山あい', '家賃が安い<br>口コミとSNSが頼り', '人口10万人あたり', '51.3件', '山梨。全国平均の4.6倍', '03')]
cs = ''.join(f'''<div class="c"><div class="hole"></div><div class="key">{n}</div><div class="pl">{a}</div><div class="gm"><small>ゲームでは</small>{b}</div>
<div class="st"><small>{c}</small><b>{d}</b><span>{e}</span></div></div>''' for a, b, c, d, e, n in cards)
css = f'''<style>.cs{{display:flex;flex-direction:column;gap:26px;margin-top:34px}}
.c{{position:relative;display:grid;grid-template-columns:250px 1fr 400px;align-items:center;gap:22px;padding:30px 36px 30px 92px;border-radius:18px;color:#3b2414;
background:url("{GRAIN}"),linear-gradient(180deg,#e6c493,#cfa46b);box-shadow:0 8px 0 #7d5634,0 14px 30px rgba(0,0,0,.45)}}
.hole{{position:absolute;left:30px;top:50%;width:28px;height:28px;margin-top:-14px;border-radius:50%;background:#1c120c;box-shadow:inset 0 3px 4px rgba(0,0,0,.6),0 0 0 6px #b88a55}}
.key{{position:absolute;right:22px;top:14px;font-family:'Dela Gothic One';font-size:24px;color:#8a5e36}}
.pl{{font-family:'Dela Gothic One';font-size:54px}}.gm{{font-size:31px;font-weight:900;line-height:1.45}}
.gm small,.st small{{display:block;font-size:23px;color:#7a5232;font-weight:900;margin-bottom:4px}}
.st b{{display:block;font-family:'Dela Gothic One';font-weight:400;font-size:54px;color:#b3301a;line-height:1.15}}.st span{{font-size:25px;font-weight:900}}</style>'''
figs['fig-places'] = page('06', '「THE SAUNA」の3つの場所を<br><em>現実の統計</em>と比べる', '', css + f'<div class="cs">{cs}</div>',
    '出典：厚生労働省「衛生行政報告例」、サウナイキタイ（2026年12月20日取得）、総務省「人口推計」')

for k, html in figs.items():
    open(os.path.join(H, k + '.html'), 'w', encoding='utf-8').write(html)
json.dump(list(figs) + ['eyecatch'], open(os.path.join(H, 'figs.json'), 'w'))
print('wrote', list(figs))
