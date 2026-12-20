# 統計の図5枚と要点・出典を A4 1枚の HTML にまとめる。node render-pdf.js で PDF にする。
import os
H = os.path.dirname(os.path.abspath(__file__))
kpi = [
    ('1,669万人', 'サウナ愛好家（2025年度）', '2019年度の2,824万人から1,155万人減'),
    ('254万人', 'ヘビーサウナー（月4回以上）', '前年度から35%増。2019年度は335万人'),
    ('2,170', '「サウナ風呂」許可施設（2025年度末）', '2020年度の1,365から1.6倍'),
    ('51.3件', '山梨県の人口10万人あたり施設数', '全国平均11.2件の4.6倍'),
]
figs = ['fig1-sauna-population', 'fig2-sauna-buro', 'fig6-permits', 'fig4-prefecture', 'fig5-finland']
src = [
    '日本サウナ・温冷浴総合研究所「日本のサウナ実態調査2026」（2026年3月発表。18〜69歳1万人のネット調査を人口推計でウエイトバック）',
    '厚生労働省「衛生行政報告例」各年度（e-Stat）。「サウナ風呂」は公衆浴場の許可区分の1つで、サウナのある施設の全数ではない。許可と廃止の件数は公衆浴場全体',
    'サウナイキタイ 都道府県別の施設数（2026年12月20日取得、国内13,924件）／総務省「人口推計」（2024年10月1日）',
    'Statistics Finland「Dwelling stock and amenities 1960–2019」／thisisFINLAND（約330万は別荘・公衆サウナを含む推計）',
]
k = ''.join(f'<div class="k"><b>{a}</b><span>{b}</span><i>{c}</i></div>' for a, b, c in kpi)
g = '<div class="g g2">' + ''.join(f'<img src="../{f}.png">' for f in figs[:2]) + '</div><div class="g g3">' + ''.join(f'<img src="../{f}.png">' for f in figs[2:]) + '</div>'
s = ''.join(f'<li>{x}</li>' for x in src)
html = f'''<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Noto+Sans+JP:wght@500;700;900&display=block" rel="stylesheet">
<style>
@page{{size:A4;margin:0}}
*{{box-sizing:border-box}}
html,body{{margin:0;background:#1c120c;color:#fbf1e2;font-family:'Noto Sans JP',sans-serif;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.p{{background:radial-gradient(ellipse 80% 18% at 50% 0%,rgba(255,235,210,.12),transparent 70%),radial-gradient(ellipse 90% 12% at 50% 100%,rgba(240,100,42,.22),transparent 70%),repeating-linear-gradient(90deg,#22160e 0 22mm,#160e08 22mm 22.5mm);width:210mm;height:297mm;padding:8mm 9mm 6mm;display:flex;flex-direction:column;gap:2mm;overflow:hidden}}
h1{{margin:0;font:400 19pt/1.25 'Dela Gothic One';text-shadow:0 .6mm 0 #0b0604}}h1 em{{font-style:normal;color:#ffcf5a}}
.lead{{margin:1mm 0 0;font-size:8.6pt;color:#c9a888;font-weight:700}}
.ks{{display:grid;grid-template-columns:repeat(4,1fr);gap:2.4mm}}
.k{{border-top:1mm solid #b98b5a;background:rgba(12,7,4,.62);border-radius:2mm;padding:2.4mm 2.8mm;display:flex;flex-direction:column;gap:.6mm}}
.k b{{font:400 16pt 'Dela Gothic One';color:#ffcf5a}}
.k span{{font-size:7pt;font-weight:700;color:#fbf1e2;line-height:1.35}}
.k i{{font-style:normal;font-size:6.6pt;color:#c9a888;font-weight:500}}
.g{{display:grid;gap:2mm;align-items:start}}.g2{{grid-template-columns:1fr 1fr}}.g3{{grid-template-columns:1fr 1fr 1fr}}
.g img{{width:100%;display:block;border-radius:2mm;border:.3mm solid #5c4030}}
.side{{background:rgba(12,7,4,.62);border-radius:2mm;padding:3mm 3.4mm;font-size:7pt;line-height:1.55;color:#e6d3bd}}
.side h2{{margin:0 0 1.2mm;font-size:8.6pt;color:#fbf1e2}}
.side ol{{margin:0 0 2mm;padding-left:4mm}}
.side ul{{margin:0;padding-left:4mm;color:#c9a888;font-size:6.4pt}}
.pts{{margin:0;padding:2.2mm 3mm 2.2mm 7mm;background:rgba(12,7,4,.62);border-radius:2mm;font-size:7.4pt;line-height:1.55;color:#f3e5d2;font-weight:500}}
.src{{margin:0;padding-left:3.5mm;font-size:6.3pt;line-height:1.55;color:#c9a888}}
.sbox{{background:rgba(12,7,4,.62);border-radius:2mm;padding:3mm}}.sbox h2{{margin:0 0 1.5mm;font-size:8.5pt}}
.sbox li{{margin-bottom:1.2mm}}
.f{{margin-top:auto;display:flex;flex-direction:column;gap:1mm}}
.by{{font-size:6.4pt;color:#c9a888;text-align:right}}
</style></head><body><div class="p">
<div><h1>数字で見る、<em>日本と世界のサウナ</em></h1>
<p class="lead">サウナに行く人はコロナ禍で減ったまま。一方で「サウナ風呂」の施設は増えている</p></div>
<div class="ks">{k}</div>
<ol class="pts">
<li>年に1回以上行く人は2021年度に約1,000万人減り、その後は1,600〜1,800万人台。減ったのは主にライト層（年1回〜2、3か月に1回）</li>
<li>月4回以上のヘビー層は2025年度に増えたが、2018〜2020年度の約340万人にはまだ届かない</li>
<li>「サウナ風呂」の許可施設は2020年度を底に47都道府県すべてで増加。銭湯は30年で約4分の1に</li>
<li>公衆浴場の新規の許可は2020年度の651件から増え、2023年度は廃止を上回った</li></ol>
{g}
<div class="f"><ul class="src">{s}</ul><span class="by">作成：Ken.T（2026年12月20日）</span></div>
</div></body></html>'''
open(os.path.join(H, 'onepager.html'), 'w', encoding='utf-8').write(html)
print('ok')
