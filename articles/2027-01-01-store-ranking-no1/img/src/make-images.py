# 本文の図と見出し画像。この記事のフォルダで python3 img/src/make-images.py [インサイトの画面写真] を実行し、
# できた HTML を node img/src/render.js で PNG にする。
# フォローの数は本人に出してよいか確認していないので、画面写真からは閲覧数とグラフだけを切り抜く。
import csv, sys
from datetime import datetime as D
S='img/src/'
if len(sys.argv)>1:
    from PIL import Image
    im=Image.open(sys.argv[1]).convert('RGB'); k=im.width/923
    a,b=[im.crop((0,int(t*k),im.width,int(u*k))) for t,u in((480,697),(945,1682))]
    o=Image.new('RGB',(im.width,a.height+b.height),'white'); o.paste(a,(0,0)); o.paste(b,(0,a.height)); o.save(S+'reel.png')
rows=[(D.strptime(r['datetime_jst'],'%Y-%m-%d %H:%M'),int(r['rank'])) for r in csv.DictReader(open('data/ranking.csv'))][1:]
t0,t1=D(2026,12,23),D(2027,1,2)
X=lambda t:100+(t-t0)/(t1-t0)*1020
Y=lambda r:40+(r-1)*22
CSS='''<meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Noto+Sans+JP:wght@500;700;900&display=block" rel="stylesheet">
<style>body{margin:0}.w{width:1280px;box-sizing:border-box;position:relative;background:#0e1524;color:#f5f7fa;font-family:'Noto Sans JP',sans-serif;overflow:hidden}
h1{margin:0;font-weight:900;font-size:50px}svg text{font-family:'Noto Sans JP',sans-serif;font-weight:700}</style>'''
g=''
for r in (1,5,10,15,20,25):
    g+=f'<line x1="100" x2="1120" y1="{Y(r)}" y2="{Y(r)}" stroke="{"#ffd54a" if r==1 else "#2b3650"}" stroke-width="{4 if r==1 else 2}" {"stroke-dasharray=\'14 10\'" if r==1 else ""}/><text x="84" y="{Y(r)+10}" font-size="28" text-anchor="end" fill="{"#f5f7fa" if r==1 else "#96a0b2"}">{r}位</text>'
for i,l in enumerate('12/23 24 25 26 27 28 29 30 31 1/1'.split()):
    g+=f'<text x="{100+102*i+51}" y="{Y(25)+48}" font-size="28" text-anchor="middle" fill="#96a0b2">{l}</text>'
# 10万回を超えたリールを出した日（インサイトのグラフの始まりの日）。時刻は分からないので、その日の欄の中央に置く
for day,l in ((3,'18万回'),(5,'10万回'),(7,'10万回')):
    x=100+102*day+51
    g+=f'<line x1="{x}" x2="{x}" y1="{Y(5)+6}" y2="{Y(25)}" stroke="#ff7ac8" stroke-width="3" stroke-dasharray="4 8"/><rect x="{x-56}" y="{Y(5)-40}" width="112" height="46" rx="10" fill="#ff7ac8"/><text x="{x}" y="{Y(5)-7}" font-size="28" text-anchor="middle" fill="#0e1524">{l}</text>'
pts=' '.join(f'{X(t):.1f},{Y(r)}' for t,r in rows)
g+=f'<polyline points="{pts}" fill="none" stroke="#5aa9ff" stroke-width="6" stroke-linejoin="round" stroke-linecap="round"/>'
lab={7:(58,12),22:(-42,46),19:(0,-26)}
for i,(t,r) in enumerate(rows):
    if i in(0,len(rows)-1) or r==22:
        dx,dy=lab[r]
        g+=f'<circle cx="{X(t):.1f}" cy="{Y(r)}" r="11" fill="#5aa9ff" stroke="#0e1524" stroke-width="4"/><text x="{X(t)+dx:.1f}" y="{Y(r)+dy}" font-size="38" text-anchor="middle" fill="#f5f7fa">{r}位</text>'
g+=f'<text x="1120" y="{Y(1)+42}" font-size="32" text-anchor="end" fill="#f5f7fa">今年の目標</text>'
open(S+'fig-rank.html','w').write(CSS+f'<div class="w" style="padding:48px 50px 36px"><h1>順位と、10万回を超えたリールを出した日</h1><svg width="1180" height="640" style="margin-top:24px">{g}</svg><div style="font-size:24px;color:#96a0b2">App Storeの有料ゲーム・ストラテジー。12/23 18:07〜1/1 8:56の記録（初日の朝の116位は除く）<br>ピンクは10万回を超えたリールを出した日。回数は1月1日時点の閲覧数</div></div>')
open(S+'fig-reel.html','w').write(CSS+'<div class="w" style="padding:40px"><img src="reel.png" style="display:block;width:900px;margin:0 auto;border-radius:24px"></div>')
open(S+'eyecatch.html','w').write(CSS+'''<div class="w" style="height:670px"><div style="position:absolute;right:40px;top:40px;width:470px;height:590px;border-radius:24px;background:url(game.png) -505px -180px/1850px auto"></div>
<div style="position:absolute;left:60px;top:70px;font-weight:700;font-size:44px">サウナ経営ゲームで</div>
<div style="position:absolute;left:54px;top:150px;font-weight:900;font-size:112px;line-height:1.15;white-space:nowrap">今年はストア<br><span style="color:#ffd54a;font-size:230px;line-height:1.1">1位</span>へ</div>
<div style="position:absolute;left:60px;bottom:44px;font-weight:700;font-size:32px">Ken.T ｜ THE SAUNA開発者</div></div>''')

# 18万回のあとに出したリールから3本。画面写真からグラフだけを切り抜いた（img/src/reel-a〜c.png）。題・日付の文字・フォローの数は足さない。
P=''.join(f'<div style="flex:1;background:#fff;border-radius:20px;padding:26px 14px 18px;color:#0e1524;text-align:center"><div style="font-weight:700;font-size:28px;color:#5b6475">閲覧数</div><div style="font-weight:900;font-size:68px;line-height:1.25">{v}</div><img src="reel-{n}.png" style="display:block;width:100%;margin-top:18px"></div>' for n,v in (('a','108,063'),('b','19,523'),('c','108,614')))
open(S+'fig-reels.html','w').write(CSS+f'<div class="w" style="padding:44px 36px 36px"><h1 style="font-size:46px">18万回のあとに出したリールから3本</h1><div style="display:flex;gap:20px;margin-top:30px">{P}</div><div style="font-size:24px;color:#96a0b2;margin-top:24px">赤紫の線がこのリール、点線がふだんのリール。縦の目盛りは3本で違います</div></div>')
