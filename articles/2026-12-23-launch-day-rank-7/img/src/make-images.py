# 見出し画像と本文の図。リポジトリの直下で python3 articles/2026-12-23-launch-day-rank-7/img/src/make-images.py [元の画面写真のフォルダ]
# 元の画面写真には本名（デベロッパの欄）が写っているので、リポジトリには切り抜いたものだけを置く（img/src/rank-*.png）。
# 元のフォルダを渡したときだけ、切り抜き直す。
import sys
from PIL import Image, ImageDraw, ImageFont
FP='/tmp/claude-0/s/735588363923/scratchpad/fonts/NotoSansJP.ttf'
D='articles/2026-12-23-launch-day-rank-7/img/'
def font(size,w='Bold'):
    f=ImageFont.truetype(FP,size); f.set_variation_by_name(w); return f
bg=(14,21,36); white=(245,247,250); gray=(150,160,178); acc=(255,213,74)
if len(sys.argv)>1:
    R=sys.argv[1]; k=1179/923   # 画面写真は 1179 幅。座標は 923 幅で測った
    def crop(f,box): return Image.open(R+'/'+f).convert('RGB').crop(tuple(int(v*k) for v in box))
    crop('appstore-morning.jpg',(285,560,545,780)).save(D+'src/rank-morning.png')   # 9:40
    crop('appstore.jpg',(285,990,545,1210)).save(D+'src/rank-evening.png')          # 18:07
    crop('ranking.png',(0,430,923,1795)).save(D+'src/rank-list.png')                # 18:08 の1〜7位
    crop('ranking.png',(0,1395,923,1795)).save(D+'src/rank-list-67.png')
L=lambda f:Image.open(D+'src/'+f).convert('RGB')

# 朝と夕方の順位と、夕方のランキングの一覧
m,e,lst=L('rank-morning.png'),L('rank-evening.png'),L('rank-list.png')
W=1280; pad=40
cw=300; m=m.resize((cw,int(m.height*cw/m.width))); e=e.resize((cw,int(e.height*cw/e.width)))
lw=W-pad*3-cw; lst=lst.resize((lw,int(lst.height*lw/lst.width)))
H=150+lst.height+50
im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
d.text((pad,44),'配信初日のランキング（有料ゲーム・ストラテジー）',font=font(44,'Black'),fill=white)
y=150
d.text((pad,y),'朝 9:40',font=font(34,'Black'),fill=gray); im.paste(m,(pad,y+56))
y2=y+56+m.height+60
d.text((pad,y2-6),'▼',font=font(40,'Black'),fill=acc)
y3=y2+60
d.text((pad,y3),'夕方 18:07',font=font(34,'Black'),fill=acc); im.paste(e,(pad,y3+56))
im.paste(lst,(pad*2+cw,150))
# 7位の行をかこむ
ry=150+int(lst.height*(1592-430)/(1795-430))   # 7位の行は 923 幅で y=1592 から
d.rounded_rectangle((pad*2+cw-6,ry,W-pad+6,150+lst.height-4),radius=16,outline=acc,width=6)
im.save(D+'fig-rank.png'); print('fig-rank',im.size)

# 見出し画像（1280×670）
W,H=1280,670
im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
r=L('rank-list-67.png').crop((0,int(400*1179/923*0.5),1179,int(400*1179/923)))  # 7位の行
r=r.resize((640,int(r.height*640/r.width)))
im.paste(r,(W-640-30,H-r.height-36))
d.rounded_rectangle((W-640-36,H-r.height-42,W-24,H-30),radius=18,outline=acc,width=5)
d.text((60,80),'個人開発のサウナ経営ゲームが',font=font(42,'Bold'),fill=white)
d.text((52,150),'配信初日に',font=font(100,'Black'),fill=white)
d.text((52,280),'ストラテジー',font=font(100,'Black'),fill=white)
d.text((730,150),'7位',font=font(210,'Black'),fill=acc)
d.text((60,590),'Ken.T ｜ THE SAUNA開発者',font=font(30,'Bold'),fill=white)
im.save(D+'eyecatch.png'); print('eyecatch',im.size)
