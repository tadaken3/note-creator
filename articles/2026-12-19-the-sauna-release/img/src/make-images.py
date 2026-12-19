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
# 見出し画像（1280×670）。明るいままの絵を、紺の帯と黄色の帯ではさむ
navy=(14,21,36); white=(250,250,250); yel=(255,213,74)
W,H=1280,670
TOP,BOT=255,200
s=Image.open(S+'creative/search.png').convert('RGB')
sc=W/s.width*1.0; s=s.resize((int(s.width*sc)+1,int(s.height*sc)+1),Image.NEAREST)
y0=int((s.height-H)*0.62)+25; art=ImageEnhance.Color(s.crop((0,y0,W,y0+H))).enhance(1.15)
im=art.copy()
d=ImageDraw.Draw(im)
d.rectangle((0,0,W,TOP),fill=navy)
d.text((W//2,52),'サウナ好きのための',font=font(66,'Black'),fill=yel,anchor='mm')
d.text((W//2,165),'サウナのゲームを',font=font(140,'Black'),fill=white,anchor='mm')
d.rectangle((0,H-BOT,W,H),fill=yel)
d.text((W//2,H-BOT//2-8),'リリースしました',font=font(150,'Black'),fill=navy,anchor='mm')
d.rectangle((W-372,H-BOT-44,W,H-BOT),fill=navy)
d.text((W-20,H-BOT-22),'Ken.T ｜ THE SAUNA開発者',font=font(24,'Bold'),fill=white,anchor='rm')
im.save(D+'eyecatch.png'); print(im.size)
