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
    # Xの投稿: 投稿した人のアイコン・名前・ID と、カードの中の3人のアイコンをぼかしてから置く
    from PIL import ImageFilter
    x=Image.open(R+'/x-news.png').convert('RGB').crop((0,0,586,400))
    for b in [(2,2,54,58),(54,8,500,40),(68,340,132,378)]:
        r=x.crop(b); r=r.resize((max(1,r.width//10),max(1,r.height//10))).resize(r.size,Image.NEAREST).filter(ImageFilter.GaussianBlur(4))
        x.paste(r,b[:2])
    x.save(D+'src/x-news-blur.png')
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

# Xの投稿（ぼかしたもの）に枠をつける
x=L('x-news-blur.png'); x=x.resize((x.width*2,x.height*2),Image.LANCZOS)
im=Image.new('RGB',(x.width+80,x.height+80),bg); im.paste(x,(40,40))
ImageDraw.Draw(im).rounded_rectangle((30,30,x.width+50,x.height+50),radius=20,outline=acc,width=6)
im.save(D+'fig-x-news.png'); print('fig-x-news',im.size)

# 見出し画像（1280×670）: 右にランキングの画面（見出しから7位まで）、7位の行をかこむ
W,H=1280,670
im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
r=L('rank-list-head.png')            # ranking.png の y=120〜1795（923 幅）。1〜7位と「トップダウンロード」「有料ゲーム」
h=H-40; r=r.resize((int(r.width*h/r.height),h),Image.LANCZOS)
x0=W-r.width-40; im.paste(r,(x0,20))
s7=h/(1795-120)                      # 923 幅の座標を、貼った画像の高さに直す
d.rounded_rectangle((x0-6,20+int((1592-120)*s7)-4,x0+r.width+6,20+h+4),radius=14,outline=acc,width=6)
d.text((60,80),'個人開発のサウナ経営ゲームが',font=font(40,'Bold'),fill=white)
d.text((52,150),'配信初日に',font=font(88,'Black'),fill=white)
d.text((52,262),'ストア',font=font(88,'Black'),fill=white)
d.text((52,374),'ランキング',font=font(88,'Black'),fill=white)
d.text((520,330),'7位',font=font(150,'Black'),fill=acc)
d.text((60,600),'Ken.T ｜ THE SAUNA開発者',font=font(30,'Bold'),fill=white)
im.save(D+'eyecatch.png'); print('eyecatch',im.size)
