# 統計の図5枚と要点・出典を A4 1枚の HTML にまとめる。node render-pdf.js で PDF にする。
import os
H = os.path.dirname(os.path.abspath(__file__))
kpi = [
    ('2,170', '「サウナ風呂」の許可施設（2025年度末）', '2020年度の1,365から1.6倍'),
    ('+111', '東京都で増えたサウナ風呂', '2020年度211→2025年度322。全国で最多'),
    ('1,033件', '新規の公衆浴場の許可（2023年度）', '2020年度の651件から1.6倍'),
    ('51.3件', '山梨県の人口10万人あたり施設数', '全国平均11.2件の4.6倍'),
]
figs = ['fig1-sauna-buro', 'fig3-permits', 'fig2-prefecture-growth', 'fig4-prefecture', 'fig1b-sento', 'fig5-finland']
src = [
    '厚生労働省「衛生行政報告例」各年度（e-Stat）。「サウナ風呂」は公衆浴場の許可区分の1つで、サウナのある施設の全数ではない。新規の許可の件数は公衆浴場全体',
    'サウナイキタイ 都道府県別の施設数（2026年12月20日取得、国内13,924件）／総務省「人口推計」（2024年10月1日）',
    'Statistics Finland「Dwelling stock and amenities 1960–2019」／thisisFINLAND（約330万は別荘・公衆サウナを含む推計）',
]
k = ''.join(f'<div class="k"><b>{a}</b><span>{b}</span><i>{c}</i></div>' for a, b, c in kpi)
g = '<div class="g g3">' + ''.join(f'<img src="../{f}.png">' for f in figs[:3]) + '</div><div class="g g3">' + ''.join(f'<img src="../{f}.png">' for f in figs[3:]) + '</div>'
s = ''.join(f'<li>{x}</li>' for x in src)
html = f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=DotGothic16&family=Noto+Sans+JP:wght@500;700;900&display=block" rel="stylesheet">
<style>
@page{{size:A4;margin:0}}
*{{box-sizing:border-box}}
html,body{{margin:0;background:#1d3461;color:#f3ece2;font-family:'Noto Sans JP',sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.p{{background:linear-gradient(rgba(255,255,255,.09) .4mm,transparent .4mm) 0 0/20mm 20mm,linear-gradient(90deg,rgba(255,255,255,.09) .4mm,transparent .4mm) 0 0/20mm 20mm,linear-gradient(rgba(255,255,255,.035) .2mm,transparent .2mm) 0 0/4mm 4mm,linear-gradient(90deg,rgba(255,255,255,.035) .2mm,transparent .2mm) 0 0/4mm 4mm,#1d3461;width:210mm;height:297mm;padding:8mm 9mm 6mm;display:flex;flex-direction:column;gap:2mm;overflow:hidden}}
h1{{margin:0;font:400 20pt/1.25 'DotGothic16';padding-bottom:1.5mm;border-bottom:.8mm solid #fff}}h1 em{{font-style:normal;color:#ffd25a}}
.lead{{margin:1mm 0 0;font-size:8.6pt;color:#b9c6dc;font-weight:700}}
.ks{{display:grid;grid-template-columns:repeat(4,1fr);gap:2.4mm}}
.k{{border:.9mm solid #c9d4e4;background:#2a231d;border-radius:2mm;padding:2.4mm 2.8mm;display:flex;flex-direction:column;gap:.6mm}}
.k b{{font:400 17pt 'DotGothic16';color:#ffd25a}}
.k span{{font-size:7pt;font-weight:700;color:#fbf1e2;line-height:1.35}}
.k i{{font-style:normal;font-size:6.6pt;color:#b9c6dc;font-weight:500}}
.g{{display:grid;gap:2mm;align-items:start}}.g2{{grid-template-columns:1fr 1fr}}.g3{{grid-template-columns:1fr 1fr 1fr}}
.g img{{width:100%;display:block;border-radius:2mm;border:.3mm solid #c9d4e4}}
.side{{background:#2a231d;border-radius:2mm;padding:3mm 3.4mm;font-size:7pt;line-height:1.55;color:#e6ecf5}}
.side h2{{margin:0 0 1.2mm;font-size:8.6pt;color:#fbf1e2}}
.side ol{{margin:0 0 2mm;padding-left:4mm}}
.side ul{{margin:0;padding-left:4mm;color:#b9c6dc;font-size:6.4pt}}
.pts{{margin:0;padding:2.2mm 3mm 2.2mm 7mm;background:#2a231d;border-radius:2mm;font-size:7.4pt;line-height:1.55;color:#f3ece2;font-weight:500}}
.src{{margin:0;padding-left:3.5mm;font-size:6.3pt;line-height:1.55;color:#b9c6dc}}
.sbox{{background:#2a231d;border-radius:2mm;padding:3mm}}.sbox h2{{margin:0 0 1.5mm;font-size:8.5pt}}
.sbox li{{margin-bottom:1.2mm}}
.f{{margin-top:auto;display:flex;flex-direction:column;gap:1mm}}
.by{{font-size:6.4pt;color:#b9c6dc;text-align:right}}
</style></head><body><div class="p">
<div><h1>数字で見る、<em>日本と世界のサウナ</em></h1>
<p class="lead">「サウナ風呂」の施設は5年で1.6倍。47都道府県すべてで増えている</p></div>
<div class="ks">{k}</div>
<ol class="pts">
<li>許可の区分が「サウナ風呂」の施設は、2020年度の1,365から2025年度は2,170に。47都道府県すべてで増えた</li>
<li>増えた数は東京都の+111が最多。青森県は42から85で2倍になった</li>
<li>公衆浴場の新規の許可は、2020年度の651件から2023年度は1,033件に</li>
<li>人口10万人あたりのサウナは山梨県が51.3件で1位。全国平均11.2件の4.6倍</li></ol>
{g}
<div class="f"><ul class="src">{s}</ul><span class="by">作成：Ken.T（2026年12月24日）</span></div>
</div></body></html>'''
open(os.path.join(H, 'onepager.html'), 'w', encoding='utf-8').write(html)
print('ok')
