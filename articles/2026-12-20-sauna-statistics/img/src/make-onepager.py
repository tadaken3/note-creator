# 統計の図5枚と要点・出典を A4 1枚の HTML にまとめる。node render-pdf.js で PDF にする。
import os
H = os.path.dirname(os.path.abspath(__file__))
kpi = [
    ('1,669万人', 'サウナ愛好家（2025年度）', '2019年度の2,824万人から1,155万人減'),
    ('254万人', 'ヘビーサウナー（月4回以上）', '前年度の187万人から35%増'),
    ('2,170', '「サウナ風呂」許可施設（2025年度末）', '2020年度の1,365から1.6倍'),
    ('51.3件', '山梨県の人口10万人あたり施設数', '全国平均11.2件の4.6倍'),
]
figs = ['fig1-sauna-population', 'fig2-sauna-buro', 'fig3-sento', 'fig4-prefecture', 'fig5-finland']
src = [
    '日本サウナ・温冷浴総合研究所「日本のサウナ実態調査2026」（2026年3月発表。18〜69歳1万人のネット調査を人口推計でウエイトバック）',
    '厚生労働省「衛生行政報告例」各年度（e-Stat）。「サウナ風呂」は公衆浴場の許可区分の1つで、サウナのある施設の全数ではない',
    'サウナイキタイ 都道府県別の施設数（2026年12月20日取得、国内13,924件）／総務省「人口推計」（2024年10月1日）',
    'Statistics Finland「Dwelling stock and amenities 1960–2019」／thisisFINLAND（約330万は別荘・公衆サウナを含む推計）',
]
k = ''.join(f'<div class="k"><b>{a}</b><span>{b}</span><i>{c}</i></div>' for a, b, c in kpi)
g = ''.join(f'<img src="../{f}.png">' for f in figs)
s = ''.join(f'<li>{x}</li>' for x in src)
html = f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@500;700;900&display=block" rel="stylesheet">
<style>
@page{{size:A4;margin:0}}
*{{box-sizing:border-box}}
html,body{{margin:0;background:#0e1524;color:#f5f7fa;font-family:'Noto Sans JP',sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.p{{width:210mm;height:297mm;padding:10mm 9mm 8mm;display:flex;flex-direction:column;gap:3.2mm;overflow:hidden}}
h1{{margin:0;font-size:19pt;font-weight:900;line-height:1.25}}
.lead{{margin:1mm 0 0;font-size:8.6pt;color:#96a0b2;font-weight:700}}
.ks{{display:grid;grid-template-columns:repeat(4,1fr);gap:2.4mm}}
.k{{background:#17223a;border-radius:2mm;padding:2.4mm 2.8mm;display:flex;flex-direction:column;gap:.6mm}}
.k b{{font-size:15pt;font-weight:900;color:#f5f7fa}}
.k span{{font-size:7pt;font-weight:700;color:#f5f7fa;line-height:1.35}}
.k i{{font-style:normal;font-size:6.6pt;color:#96a0b2;font-weight:500}}
.g{{display:grid;grid-template-columns:1fr 1fr;gap:2.4mm;align-items:start}}
.g img{{width:100%;display:block;border-radius:2mm;border:.3mm solid #2c3a54}}
.side{{background:#17223a;border-radius:2mm;padding:3mm 3.4mm;font-size:7pt;line-height:1.55;color:#c9d0dc}}
.side h2{{margin:0 0 1.2mm;font-size:8.6pt;color:#f5f7fa}}
.side ol{{margin:0 0 2mm;padding-left:4mm}}
.side ul{{margin:0;padding-left:4mm;color:#96a0b2;font-size:6.4pt}}
.f{{margin-top:auto;font-size:6.4pt;color:#96a0b2;display:flex;justify-content:space-between}}
</style></head><body><div class="p">
<div><h1>数字で見る、日本と世界のサウナ</h1>
<p class="lead">「ブーム」のあとも、通う人と施設は増えている。サウナ総研・厚労省・サウナイキタイ・フィンランド統計局のデータから</p></div>
<div class="ks">{k}</div>
<div class="g">{g}
<div class="side"><h2>読みどころ</h2><ol>
<li>年に1回以上行く人は2021年度に大きく減り、1,600万人台のまま。減ったのは主にライト層</li>
<li>一方で月4回以上のヘビー層は戻り、「サウナ風呂」の許可施設も2020年度を底に増えている</li>
<li>銭湯は30年で約4分の1に。サウナ風呂とは逆の動き</li>
<li>人口あたりでは山梨・長野が多く、東京・神奈川・埼玉など大都市圏は少ない</li>
<li>フィンランドは住まいの54.8%にサウナ（2019年、別荘を除く）</li></ol>
<h2>出典</h2><ul>{s}</ul></div>
</div>
<div class="f"><span>作成：Ken.T（2026年12月20日）</span></div>
</div></body></html>'''
open(os.path.join(H, 'onepager.html'), 'w', encoding='utf-8').write(html)
print('ok')
