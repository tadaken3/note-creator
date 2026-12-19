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
# 見出し画像（1280×670）。左に黄色い面と「本日／リリース」、右にロゴ入りの絵
navy=(14,21,36); yel=(255,213,74); red=(232,64,48)
W,H=1280,670; AW=700
a=Image.open(S+'creative/search_logo.png').convert('RGB')
sc=max(AW/a.width,H/a.height); a=a.resize((int(a.width*sc)+1,int(a.height*sc)+1),Image.NEAREST)
x0=int((a.width-AW)*0.42); y0=int((a.height-H)*0.6); a=a.crop((x0,y0,x0+AW,y0+H))
im=Image.new('RGB',(W,H),yel); im.paste(a,(W-AW,0))
d=ImageDraw.Draw(im)
d.polygon([(W-AW,0),(W-AW+80,0),(W-AW,H)],fill=yel)
d.text((50,26),'サウナ好きのための',font=font(50,'Black'),fill=navy)
d.text((50,88),'サウナ経営ゲーム',font=font(50,'Black'),fill=navy)
d.text((40,118),'本日',font=font(230,'Black'),fill=navy)
d.text((44,376),'リリース',font=font(132,'Black'),fill=red)
d.text((50,548),'App Storeで配信',font=font(38,'Black'),fill=navy)
d.text((50,614),'Ken.T ｜ THE SAUNA開発者',font=font(28,'Bold'),fill=navy)
# 絵の下に、ゲームのゴールを紺の帯で入れる（斜めの切り口に合わせる）
d.polygon([(W-AW+10,H-84),(W,H-84),(W,H),(W-AW,H)],fill=navy)
d.text((W-AW//2+4,H-44),'めざせムシュラン「今行くべき11施設」',font=font(36,'Black'),fill=yel,anchor='mm')
im.save(D+'eyecatch.png'); print(im.size)
