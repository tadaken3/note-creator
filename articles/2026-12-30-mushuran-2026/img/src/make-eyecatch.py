# 写真を使った見出し画像の案を作る。リポジトリの直下で
#   python3 articles/2026-12-30-mushuran-2026/img/src/make-eyecatch.py NotoSansJP.ttf 出力先のフォルダ
import sys
from PIL import Image, ImageDraw, ImageFont, ImageOps
FP,OUT=sys.argv[1:3]; D='articles/2026-12-30-mushuran-2026/img/'
def font(s,w=900):
    f=ImageFont.truetype(FP,s); f.set_variation_by_axes([w]); return f
navy=(14,21,36); yel=(255,210,84); red=(178,44,40); W,H=1280,670
def crop(name,box,size):
    im=Image.open(D+name).convert('RGB'); w,h=im.size
    return ImageOps.fit(im.crop((int(box[0]*w),int(box[1]*h),int(box[2]*w),int(box[3]*h))),size,Image.LANCZOS)
def text(d):
    d.text((46,52),'サウナ経営ゲームの開発者が選ぶ',font=font(44),fill=navy)
    d.text((40,318),'ガチ推し',font=font(168),fill=navy,anchor='ls')
    f=font(104); d.text((42,590),'サウナ',font=f,fill=navy,anchor='ls'); x=42+d.textlength('サウナ',font=f)+6
    g=font(222); d.text((x,590),'11',font=g,fill=red,anchor='ls'); x+=d.textlength('11',font=g)+6
    d.text((x,590),'軒',font=f,fill=navy,anchor='ls')
# A: メッシュ君と横綱を大きく
a=Image.new('RGB',(W,H),yel); d=ImageDraw.Draw(a); text(d)
a.paste(crop('fig-yokozuna.jpg',(.0,.04,.87,1),(W-764,H)),(764,0)); d.rectangle((758,0,763,H),fill=navy); a.save(OUT+'/eyecatch-a.png',optimize=True)
# B: 看板の写真3枚
b=Image.new('RGB',(W,H),yel); d=ImageDraw.Draw(b); text(d)
P=[('fig-yokozuna.jpg',(0,.435,.87,.76)),('fig-soka.jpg',(.012,.035,.655,.59)),('fig-shikiji.jpg',(.2,.46,.9,.76))]
s,t=492,206
for i,(n,box) in enumerate(P):
    x,y=772,16+i*(t+10); b.paste(crop(n,box,(s,t)),(x,y)); d.rectangle((x-3,y-3,x+s+2,y+t+2),outline=navy,width=5)
b.save(OUT+'/eyecatch-b.png',optimize=True)
