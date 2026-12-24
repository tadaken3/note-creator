# 統計の図を作る（THE SAUNA のゲーム画面ふう）。
# 紺の方眼の台紙に、ゲームと同じこげ茶のパネル、上のステータス欄、黄色いバー、ドット文字、
# 「90℃」「16℃」「待ち15」のような札を使う。前の版は make-figs-v3.py.bak（サウナ室の板張り）。
# 使い方: python3 make-figs.py && node render.js
import csv, os, json
H = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(H, '..', '..', 'data')
NAVY, NAVY2 = '#1d3461', '#16294d'      # 台紙（設計図の方眼）
PANEL, HUD, FRAME = '#2a231d', '#1b1612', '#c9d4e4'
TEXT, DIM = '#f3ece2', '#a89a8a'
GOLD, GOLD_DIM, TRACK = '#ffd25a', '#8c7436', '#3d342c'
GREEN, PINK = '#8fdc6a', '#ff8aa8'      # ゲームの「また来たい」と低い★の色
HOT, COLD = '#ff9a3c', '#5cc0f0'        # 「90℃」の札と水風呂の色
PEACH = '#f6c08a'
W = 1280
CW = 1068                                # パネルの中の幅

def rows(name):
    with open(os.path.join(DATA, name), encoding='utf-8') as f:
        return list(csv.DictReader(f))

def fmt(n): return f'{n:,}'

# ---- 小さなアイコン（ゲームのステータス欄のもの） ----
MOON = f'<svg width="44" height="44" viewBox="0 0 44 44"><circle cx="22" cy="22" r="19" fill="none" stroke="{GOLD}" stroke-width="3"/><path d="M27 11a12 12 0 1 0 6 19a10 10 0 1 1-6-19z" fill="{GOLD}"/></svg>'
COIN = f'<svg width="40" height="40" viewBox="0 0 40 40"><circle cx="20" cy="20" r="17" fill="{GOLD}"/><circle cx="20" cy="20" r="17" fill="none" stroke="#c98a1e" stroke-width="3"/><text x="20" y="28" font-size="20" font-weight="900" text-anchor="middle" fill="#a0601a" font-family="DotGothic16">¥</text></svg>'
PERSON = '<svg width="34" height="40" viewBox="0 0 34 40"><rect x="10" y="2" width="14" height="14" rx="3" fill="#f0c9a0"/><rect x="3" y="19" width="28" height="19" rx="4" fill="#4a86d8"/></svg>'
STAR = f'<svg width="40" height="40" viewBox="0 0 24 24"><path d="M12 2l3 7h7l-5.5 4.5 2 7.5-6.5-4.5-6.5 4.5 2-7.5L2 9h7z" fill="{GOLD}"/></svg>'

def hud(items):
    return '<div class="hud">' + ''.join(f'<div class="hi">{i}</div>' for i in items) + '</div>'

def tag(text, kind='wait'):
    return f'<span class="tag {kind}">{text}</span>'

def page(no, title, body, note):
    return f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=DotGothic16&family=Noto+Sans+JP:wght@500;700;900&display=block" rel="stylesheet">
<style>body{{margin:0;background:{NAVY}}}
.w{{width:{W}px;box-sizing:border-box;padding:56px 64px 40px;position:relative;font-family:'DotGothic16',sans-serif;color:{TEXT};
 background:linear-gradient(rgba(255,255,255,.10) 2px,transparent 2px) 0 0/120px 120px,linear-gradient(90deg,rgba(255,255,255,.10) 2px,transparent 2px) 0 0/120px 120px,
 linear-gradient(rgba(255,255,255,.04) 1px,transparent 1px) 0 0/24px 24px,linear-gradient(90deg,rgba(255,255,255,.04) 1px,transparent 1px) 0 0/24px 24px,{NAVY}}}
.w:before{{content:'';position:absolute;inset:14px;border:3px solid rgba(255,255,255,.75);pointer-events:none}}
.w:after{{content:'';position:absolute;inset:24px;border:1.5px solid rgba(255,255,255,.35);pointer-events:none}}
.no{{display:inline-block;font-size:26px;color:{NAVY};background:{PEACH};padding:4px 16px;border-radius:6px;letter-spacing:.04em}}
h1{{margin:18px 0 0;font-weight:400;font-size:60px;line-height:1.3;letter-spacing:.02em;padding-bottom:22px;border-bottom:5px solid #fff}}
h1 em{{font-style:normal;color:{GOLD}}}
.win{{margin-top:36px;border:6px solid {FRAME};border-radius:20px;background:{PANEL};overflow:hidden;box-shadow:0 10px 0 rgba(0,0,0,.25)}}
.hud{{display:flex;align-items:center;justify-content:space-between;gap:20px;background:{HUD};padding:18px 30px;border-bottom:4px solid #3a2f26}}
.hi{{display:flex;align-items:center;gap:12px;font-size:36px;white-space:nowrap}}
.hi .g{{color:{GOLD}}}.hi .gr{{color:{GREEN}}}.hi .pk{{color:{PINK}}}.hi .big{{font-size:52px}}
.body{{padding:30px 42px 34px}}
.foot{{display:flex;align-items:center;gap:22px;background:{HUD};padding:16px 26px;border-top:4px solid #3a2f26;font-size:34px}}
.btn{{background:#5a4636;color:#f3e6d6;border-radius:10px;padding:8px 26px;box-shadow:inset 0 -5px 0 rgba(0,0,0,.3)}}
.btn.on{{background:#b4532f}}
.tag{{display:inline-block;padding:4px 14px;font-size:34px;line-height:1.2;border-radius:4px;white-space:nowrap}}
.tag.wait{{background:#9a4a2e;color:#fbe2cf}}.tag.hot{{background:#2b1d12;color:{HOT};border:2px solid #4a3220}}
.tag.cold{{background:#1f5a9a;color:#fff}}.tag.goal{{background:#1b1612;color:{GOLD};border:3px solid {GOLD}}}
.tag.good{{background:#1b1612;color:{GREEN};border:3px solid {GREEN}}}.tag.bad{{background:#1b1612;color:{PINK};border:3px solid {PINK}}}
.note{{display:flex;justify-content:space-between;gap:40px;margin-top:26px;font:500 22px/1.6 'Noto Sans JP',sans-serif;color:#b9c6dc}}
.note b{{font-weight:700;color:#e6ecf5;white-space:nowrap}}
svg text{{font-family:'DotGothic16',sans-serif}}
</style></head><body><div class="w">
<span class="no">サウナの統計 {no}</span>
<h1>{title}</h1>
{body}
<div class="note"><span>{note}</span><b>Ken.T ｜ THE SAUNA開発者</b></div>
</div></body></html>'''

def win(hud_items, inner, foot=''):
    return f'<div class="win">{hud(hud_items)}<div class="body">{inner}</div>{f"<div class=foot>{foot}</div>" if foot else ""}</div>'

def bar_rows(items, vmax, label_w=190, val_w=200, extra_w=0, rh=74, sel=()):
    """経営メニューのバー。items = [(名前, 値, 表示, 強調か, 右の列)]"""
    track = CW - 84 - label_w - val_w - extra_w - 40
    h = rh * len(items) + 10
    s = [f'<svg width="{CW-84}" height="{h}">']
    for i, it in enumerate(items):
        y = i * rh + 5
        if it is None:
            s.append(f'<text x="{label_w}" y="{y+rh/2+12}" fill="{DIM}" font-size="34">︙</text>'); continue
        name, v, disp, hi, extra = it
        if name in sel:
            s.append(f'<rect x="2" y="{y+2}" width="{CW-88}" height="{rh-4}" rx="12" fill="none" stroke="#e8eef8" stroke-width="4"/>')
        bh = 30; by = y + (rh - bh) / 2
        bw = max(bh, track * v / vmax)
        s.append(f'<text x="22" y="{y+rh/2+13}" fill="{TEXT}" font-size="38">{name}</text>')
        s.append(f'<rect x="{label_w}" y="{by}" width="{track}" height="{bh}" rx="9" fill="{TRACK}"/>')
        c = GOLD if hi else GOLD_DIM
        s.append(f'<rect x="{label_w}" y="{by}" width="{bw}" height="{bh}" rx="9" fill="{c}"/>')
        s.append(f'<rect x="{label_w+6}" y="{by+4}" width="{max(0,bw-12)}" height="5" rx="2" fill="{"#fff1b8" if hi else "#a88d4a"}"/>')
        s.append(f'<text x="{label_w+track+22}" y="{y+rh/2+14}" fill="{GOLD if hi else "#d8c79a"}" font-size="{42 if hi else 38}">{disp}</text>')
        if extra:
            txt, col = extra
            s.append(f'<text x="{CW-84-22}" y="{y+rh/2+14}" fill="{col}" font-size="38" text-anchor="end">{txt}</text>')
    s.append('</svg>')
    return ''.join(s)

def line_chart(xs, ys, ymin, ymax, step, xlabels, hi=(), tags=(), unit=lambda v: fmt(v), ch=440, R=60, color=None, extra=()):
    """ゲームの色の折れ線。点はドットの四角、下はしま模様で塗る。tags = [(x, y, dx, dy, html)]"""
    color = color or GOLD
    cw = CW - 84; L, T = 110, 64
    X = lambda v: L + 44 + (v - xs[0]) / (xs[-1] - xs[0]) * (cw - L - R - 44)
    Yv = lambda v: T + ch - (v - ymin) / (ymax - ymin) * ch
    s = [f'<svg width="{cw}" height="{T+ch+70}"><defs><pattern id="scan" width="8" height="8" patternUnits="userSpaceOnUse">'
         f'<rect width="8" height="4" fill="{color}" fill-opacity=".22"/></pattern></defs>']
    g = ymin
    while g <= ymax:
        s.append(f'<rect x="{L}" y="{Yv(g)-1}" width="{cw-L-R+30}" height="2" fill="{"#6a5c4e" if g == ymin else "#40362d"}"/>')
        s.append(f'<text x="{L-18}" y="{Yv(g)+11}" fill="{DIM}" font-size="30" text-anchor="end">{unit(g)}</text>')
        g += step
    for xv, lab in xlabels:
        s.append(f'<text x="{X(xv)}" y="{T+ch+54}" fill="{TEXT if xv in hi else DIM}" font-size="32" text-anchor="middle">{lab}</text>')
    for eys, ec in extra:
        ep = ' '.join(f'{X(x):.0f},{Yv(y):.0f}' for x, y in zip(xs, eys))
        s.append(f'<polyline points="{ep}" fill="none" stroke="#000" stroke-opacity=".4" stroke-width="12" transform="translate(0,6)"/>')
        s.append(f'<polyline points="{ep}" fill="none" stroke="{ec}" stroke-width="10" stroke-linejoin="round"/>')
        for x, y in zip(xs, eys):
            if x in hi:
                s.append(f'<rect x="{X(x)-17}" y="{Yv(y)-17}" width="34" height="34" fill="{ec}" stroke="#fff" stroke-width="5"/>')
            else:
                s.append(f'<rect x="{X(x)-9}" y="{Yv(y)-9}" width="18" height="18" fill="{ec}" stroke="{PANEL}" stroke-width="4"/>')
    pts = ' '.join(f'{X(x):.0f},{Yv(y):.0f}' for x, y in zip(xs, ys))
    s.append(f'<polygon points="{X(xs[0]):.0f},{Yv(ymin):.0f} {pts} {X(xs[-1]):.0f},{Yv(ymin):.0f}" fill="url(#scan)"/>')
    s.append(f'<polyline points="{pts}" fill="none" stroke="#000" stroke-opacity=".4" stroke-width="12" transform="translate(0,6)"/>')
    s.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="10" stroke-linejoin="round"/>')
    for x, y in zip(xs, ys):
        if x in hi:
            s.append(f'<rect x="{X(x)-17}" y="{Yv(y)-17}" width="34" height="34" fill="{color}" stroke="#fff" stroke-width="5"/>')
        else:
            s.append(f'<rect x="{X(x)-9}" y="{Yv(y)-9}" width="18" height="18" fill="{color}" stroke="{PANEL}" stroke-width="4"/>')
    s.append('</svg>')
    t = ''.join(f'<div style="position:absolute;left:{X(x)+dx:.0f}px;top:{Yv(y)+dy:.0f}px">{html}</div>' for x, y, dx, dy, html in tags)
    return f'<div style="position:relative">{"".join(s)}{t}</div>'

figs = {}

# 01 「サウナ風呂」の施設（年ごとのバー）
b = [r for r in rows('mhlw_public_baths_by_type.csv') if int(r['年度']) >= 2020]
bx = [int(r['年度']) for r in b]; sv = [int(r['私営 サウナ風呂']) for r in b]
inner = line_chart(bx, sv, 1000, 2400, 200, [(y, f'{y}年度') for y in bx], hi=(2020, 2025),
    tags=[(2020, sv[0], 34, 6, tag(f'{fmt(sv[0])}', 'wait')),
          (2025, sv[-1], -150, -96, tag(f'{fmt(sv[-1])}', 'goal')),
])
figs['fig1-sauna-buro'] = page('01', '「サウナ風呂」の施設は<br>5年で<em>1.6倍</em>に増えた',
    win([f'{MOON}<span>2020→2025年度</span>', f'<span>サウナ風呂 <span class="g big">{fmt(sv[-1])}</span></span>', f'<span class="gr big">1.6倍▲</span>'],
        inner, f'<span class="btn on">47都道府県</span><span style="color:{GREEN}">すべての都道府県で増えた</span>'),
    '公衆浴場の許可の区分が「サウナ風呂」の施設の数（各年度末）。スーパー銭湯などは別の区分のため、サウナのある施設の全数ではない。出典：厚生労働省「衛生行政報告例」')

# 02 銭湯（青の折れ線）
bb = [r for r in rows('mhlw_public_baths_by_type.csv') if int(r['年度']) >= 2010]
bbx = [int(r['年度']) for r in bb]; bse = [int(r['一般公衆浴場（銭湯）']) for r in bb]
inner = (f'<div style="font-size:32px;color:{DIM};margin:0 0 0 22px">各年度末の銭湯の数</div>'
         + line_chart(bbx, bse, 0, 6000, 1000, [(y, str(y)) for y in (2010, 2015, 2020, 2025)], hi=(2010, 2025), color=COLD, ch=420,
            tags=[(2010, bse[0], 30, -76, tag(f'{fmt(bse[0])}', 'cold')), (2025, bse[-1], -150, -96, tag(f'{fmt(bse[-1])}', 'cold'))]))
figs['fig1b-sento'] = page('05', '街の<em>銭湯</em>は<br>2025年度で2,614',
    win([f'{MOON}<span>2010→2025年度</span>', f'<span>銭湯 <span class="big" style="color:{COLD}">{fmt(bse[0])}→{fmt(bse[-1])}</span></span>'], inner),
    '一般公衆浴場（銭湯）の数（各年度末）。2010年度は宮城・福島の一部を含まない。出典：厚生労働省「衛生行政報告例」')

# 02 増えた都道府県（上位5）
up = [('東京都', 111, 211), ('長野県', 63, None), ('愛知県', 46, None), ('青森県', 43, 42), ('静岡県', 36, None)]
items = [(f'{i+1}位 {n}', d, f'+{d}', i == 0, (f'{b0}→{b0+d}' if b0 else '', TEXT)) for i, (n, d, b0) in enumerate(up)]
inner = (f'<div style="font-size:32px;color:{DIM};margin:0 0 8px 22px">2020年度から2025年度に増えた「サウナ風呂」の数</div>'
         + bar_rows(items, 125, label_w=280, val_w=140, extra_w=170, rh=78, sel=('1位 東京都',)))
figs['fig2-prefecture-growth'] = page('03', 'いちばん増えたのは<br><em>東京都</em>の+111',
    win([f'{STAR}<span>増えた数ランキング</span>', f'<span>東京都 <span class="g big">211→322</span></span>', f'<span class="gr big">+111▲</span>'],
        inner, f'<span class="btn on">青森県</span><span style="color:{GREEN}">42→85で、5年で2倍</span>'),
    '許可の区分が「サウナ風呂」の施設の数（各年度末）。出典：厚生労働省「衛生行政報告例」')

# 03 新規の許可
pb = [r for r in rows('mhlw_public_baths_by_type.csv') if int(r['年度']) >= 2020]
px = [int(r['年度']) for r in pb]; pp = [int(r['営業許可件数（年度中）']) for r in pb]
j23 = px.index(2023)
inner = (f'<div style="font-size:32px;color:{DIM};margin:0 0 0 22px">その年度に新しく営業の許可を受けた公衆浴場（件）</div>'
         + line_chart(px, pp, 400, 1200, 200, [(y, f'{y}年度') for y in px], hi=(2020, 2023),
            tags=[(2020, pp[0], 34, 6, tag(f'{pp[0]}', 'wait')), (2023, pp[j23], -80, -96, tag(fmt(pp[j23]), 'goal'))]))
figs['fig3-permits'] = page('02', '新しく開く浴場は<br>2020年度から<em>1.6倍</em>に',
    win([f'{MOON}<span>2020→2023年度</span>', f'<span>新規の許可 <span class="g big">651→1,033</span></span>', f'<span class="gr big">1.6倍▲</span>'],
        inner, f'<span class="btn">2024年度から</span><span style="color:{GOLD}">880件台。2020年度より多いまま</span>'),
    '公衆浴場全体（銭湯、サウナ、スーパー銭湯などを含む）の年度中の件数で、サウナだけの数ではない。出典：厚生労働省「衛生行政報告例」')

# 04 人口あたり（上位10）
pr = rows('prefecture_saunas.csv')
for r in pr: r['v'] = float(r['人口10万人あたり登録施設数'])
pr.sort(key=lambda r: -r['v'])
avg = sum(int(r['サウナイキタイ登録施設数（2026-12-20取得）']) for r in pr) / sum(int(r['人口 千人（2024年10月1日）']) for r in pr) * 100
items = [(f'{i+1}位 {r["都道府県"]}', r['v'], f'{r["v"]:.1f}', i == 0, (f'×{r["v"]/avg:.1f}', TEXT)) for i, r in enumerate(pr[:10])]
inner = (f'<div style="display:flex;justify-content:space-between;font-size:32px;color:{DIM};margin:0 0 8px 22px">'
         f'<span>人口10万人あたりの施設数</span><span>全国平均との比</span></div>'
         + bar_rows(items, 56, label_w=280, val_w=120, extra_w=120, rh=62, sel=('1位 山梨県',)))
figs['fig4-prefecture'] = page('04', '人口あたりのサウナは<br><em>山梨県</em>が飛び抜けている',
    win([f'{STAR}<span>都道府県ランキング</span>', f'<span>山梨県 <span class="g big">51.3件</span></span>', f'<span class="gr big">×4.6</span>'],
        inner, f'<span class="btn">全国平均</span><span style="color:{GOLD}">人口10万人あたり {avg:.1f}件</span>'),
    '上位10。出典：サウナイキタイの都道府県別の施設数（2026年12月20日取得、国内13,924件）、総務省「人口推計」（2024年10月）')

# 05 フィンランド
fi = [r for r in rows('statfi_dwellings_with_sauna.csv') if r['年'] != '2018']
fx = [int(r['年']) for r in fi]; fv = [float(r['割合 %']) for r in fi]
inner = (f'<div style="font-size:32px;color:{DIM};margin:0 0 0 22px">住戸のうちサウナ付きの割合</div>'
         + line_chart(fx, fv, 0, 60, 20, [(y, f'{y}年') for y in fx], hi=(1980, 2019), unit=lambda v: f'{v:.0f}%',
            tags=[(1980, fv[0], 34, 6, tag(f'{fv[0]:.1f}%', 'wait')), (2019, fv[-1], -170, -100, tag(f'{fv[-1]:.1f}%', 'goal'))]))
figs['fig5-finland'] = page('06', 'フィンランドでは<br>住まいの<em>半分以上</em>にサウナ',
    win([f'{MOON}<span>フィンランド</span>', f'<span>サウナ付きの住戸 <span class="g big">54.8%</span></span>'],
        inner, f'<span class="btn">2019年</span><span style="color:{GOLD}">3,075,628戸のうち 1,686,213戸</span>'),
    '別荘を除く。出典：Statistics Finland「Dwelling stock and amenities 1960–2019」。別荘や公衆サウナを含めた総数は約330万とされる（thisisFINLAND）')

# 06 THE SAUNA の3つの場所（ゲームの審査員カードの形）
cards = [('都', '都心', '狭くて家賃が高い<br>サウナ好きが中心', '「サウナ風呂」は5年で', '211→322', '東京。全国で一番増えた'),
         ('街', '地方都市', '街の銭湯を継ぐ<br>常連と家族連れ', '「サウナ風呂」は5年で', '42→85', '青森。2倍に増えた'),
         ('山', '山あい', '家賃が安い<br>口コミとSNSが頼り', '人口10万人あたり', '51.3件', '山梨。全国平均の4.6倍')]
cs = ''.join(f'''<div class="c"><div class="k">{k}</div><div class="pl">{a}</div><div class="gm"><small>ゲームでは</small>{b}</div>
<div class="st"><small>{c}</small><b>{d}</b><span>{e}</span></div></div>''' for k, a, b, c, d, e in cards)
css = f'''<style>.cs{{display:grid;grid-template-columns:repeat(3,1fr);gap:26px;margin-top:40px}}
.c{{border:4px solid #fff;border-radius:16px;background:#1a2f57;padding:30px 24px 30px;text-align:center;display:flex;flex-direction:column;align-items:center;gap:14px}}
.k{{font-size:110px;line-height:1;color:{PEACH}}}
.pl{{font:900 42px 'Noto Sans JP';}}
.gm{{font:700 28px/1.5 'Noto Sans JP';color:#e6ecf5}}
.gm small,.st small{{display:block;font:500 23px 'Noto Sans JP';color:#b9c6dc;margin-bottom:4px}}
.st{{margin-top:6px;padding-top:18px;border-top:2px solid rgba(255,255,255,.3);width:100%}}
.st b{{display:block;font-weight:400;font-size:46px;color:{GOLD};line-height:1.25}}
.st span{{font:700 24px 'Noto Sans JP';color:#e6ecf5}}</style>'''
figs['fig-places'] = page('07', '「THE SAUNA」の3つの場所を<br><em>現実の統計</em>と比べる', css + f'<div class="cs">{cs}</div>',
    '出典：厚生労働省「衛生行政報告例」、サウナイキタイ（2026年12月20日取得）、総務省「人口推計」')

for k, html in figs.items():
    open(os.path.join(H, k + '.html'), 'w', encoding='utf-8').write(html)
json.dump(list(figs) + ['eyecatch'], open(os.path.join(H, 'figs.json'), 'w'))
print('wrote', list(figs))
