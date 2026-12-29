# 記事の画像を作る。リポジトリの直下で
#   python3 articles/2026-12-30-mushuran-2026/img/src/make-images.py リールの表紙.png 本のimagesフォルダ NotoSansJP.ttf
import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps
COVER,BOOK,FP=sys.argv[1:4]; D='articles/2026-12-30-mushuran-2026/img/'
def font(s,w=900):
    f=ImageFont.truetype(FP,s); f.set_variation_by_axes([w]); return f
cov=Image.open(COVER).convert('RGB')
navy=(14,21,36); yel=(255,210,84); red=(178,44,40); cream=(255,250,240); brown=(122,66,34)
ROWS=[('水風呂賞','静岡','サウナしきじ','水の質で、ととのいがこんなに違う',0,0),
('ダイブ賞','埼玉','キング&クイーン','飛び込める水風呂がサイコー',0,7),
('潜水賞','埼玉','サウナ横綱 本川越店','深い水風呂に、頭まで潜れる',1,10),
('薪の音賞','東京','かるまる池袋','パチパチ燃える音の中で、至高',1,1),
('ロウリュ賞','千葉','スパメッツァ おおたか','曲に合わせて、次々にロウリュ',0,5),
('灼熱賞','埼玉','朝霞サウナ 和','六段の熱さと、キンキンの水風呂',0,8),
('聖地賞','埼玉','草加健康センター','一段目でも汗がダラダラ',0,9),
('熱波賞','福岡','ウェルビー福岡','舞を見ているようなアウフグース',0,3),
('没入賞','東京','サウナ東京','「瞑想」の没入感。ご飯もうまい',1,2),
('空の旅賞','東京','泉天空の湯 羽田空港','寝転んで、飛行機雲を見送る',0,4),
('絶景賞','千葉','舞浜ユーラシア','夜の観覧車とスカイツリーを眺める',0,6)]
icon=lambda i: cov.crop((958,427+94*i,1038,502+94*i))   # 表紙の右端の小さい絵
W=1200; rh=112; top=190; H=top+rh*11+30
im=Image.new('RGB',(W,H),(92,46,26)); im.paste(cov.crop((0,0,1080,110)).resize((W,top)),(0,0))
d=ImageDraw.Draw(im)
d.text((W/2,98),'ムシュラン2026 ガチ推し11軒',font=font(74),fill=yel,anchor='mm',stroke_width=8,stroke_fill=navy)
for i,(a,p,n,t,m,k) in enumerate(ROWS):
    y=top+i*rh; d.rounded_rectangle((20,y,W-20,y+rh-10),16,fill=cream)
    d.rounded_rectangle((28,y+8,248,y+rh-18),12,fill=red)
    d.text((138,y+38),a,font=font(40),fill=yel,anchor='mm'); d.text((138,y+76),p,font=font(25),fill='white',anchor='mm')
    f=font(42); d.text((268,y+30),n,font=f,fill=(40,30,28),anchor='lm')
    if m:
        x=268+d.textlength(n,font=f)+18; d.rounded_rectangle((x,y+12,x+130,y+48),9,fill=(84,78,92)); d.text((x+65,y+29),'男性専用',font=font(26),fill='white',anchor='mm')
    d.text((268,y+75),t,font=font(35,700),fill=brown,anchor='lm')
    im.paste(icon(k).resize((90,84),Image.NEAREST),(W-120,y+9))
im.save(D+'fig-list.png',optimize=True)
for s,o in (('chapter02/shikiji.jpg','fig-shikiji.jpg'),('chapter06/soka-rakko.jpg','fig-soka.jpg'),('chapter06/sauna-tokyo.jpg','fig-sauna-tokyo.jpg')):
    ImageOps.exif_transpose(Image.open(BOOK.rstrip('/')+'/'+s)).convert('RGB').save(D+o,quality=90)
# 見出し画像 1280×670
W,H=1280,670; im=Image.new('RGB',(W,H),yel); d=ImageDraw.Draw(im)
d.text((50,48),'サウナ経営ゲームの開発者が選ぶ',font=font(48),fill=navy)
d.text((44,330),'ガチ推し',font=font(184),fill=navy,anchor='ls')
f=font(112); d.text((46,590),'サウナ',font=f,fill=navy,anchor='ls'); x=46+d.textlength('サウナ',font=f)+8
g=font(240); d.text((x,590),'11',font=g,fill=red,anchor='ls'); x+=d.textlength('11',font=g)+8
d.text((x,590),'軒',font=f,fill=navy,anchor='ls')
s=196; x0=W-3*s-20-24
for j,k in enumerate((0,1,4,3,7,6)):
    x=838+(j%2)*(s+14); y=36+(j//2)*(s+6)
    im.paste(icon(k).resize((s,s-8),Image.NEAREST),(x,y)); d.rectangle((x-3,y-3,x+s+2,y+s-6),outline=navy,width=6)
im.save(D+'eyecatch.png',optimize=True)
