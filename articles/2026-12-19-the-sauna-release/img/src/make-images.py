# 記事の画像を作る。リポジトリの直下で
#   python3 articles/2026-12-19-the-sauna-release/img/src/make-images.py ゲームのリポジトリの store フォルダ
import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
FP='/tmp/claude-0/s/735588363923/scratchpad/fonts/NotoSansJP.ttf'  # Noto Sans JP（可変フォント）
S=sys.argv[1].rstrip('/')+'/'
D='articles/2026-12-19-the-sauna-release/img/'
def font(size,w='Bold'):
    f=ImageFont.truetype(FP,size); f.set_variation_by_name(w); return f
# ストア用の画面写真（2868×1320）を半分にして使う
for src,dst in (('01','fig-store'),('06','fig-mushuran')):
    im=Image.open(S+f'screenshots/iphone69/{src}.png').convert('RGB')
    im.resize((1434,660),Image.LANCZOS).save(D+dst+'.png')
# 見出し画像（1280×670）
bg=(14,21,36); white=(245,247,250); acc=(255,213,74)
W,H=1280,670
s=Image.open(S+'creative/header.png').convert('RGB')
sc=max(W/s.width,H/s.height); s=s.resize((int(s.width*sc)+1,int(s.height*sc)+1),Image.LANCZOS)
x0=(s.width-W)//2; y0=(s.height-H)//2; s=s.crop((x0,y0,x0+W,y0+H))
im=Image.blend(ImageEnhance.Brightness(s).enhance(0.6),Image.new('RGB',(W,H),bg),0.4)
d=ImageDraw.Draw(im)
def t(xy,text,f,fill): d.text(xy,text,font=f,fill=fill,stroke_width=6,stroke_fill=bg)
t((64,60),'サウナ経営ゲーム「THE SAUNA」',font(40,'Bold'),white)
t((56,150),'自分のゲームを',font(128,'Black'),white)
t((56,320),'リリースしました',font(128,'Black'),acc)
t((64,560),'Ken.T ｜ THE SAUNA開発者',font(30,'Bold'),white)
im.save(D+'eyecatch.png'); print(im.size)
