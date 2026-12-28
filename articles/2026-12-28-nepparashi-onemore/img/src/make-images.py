# 記事の画像を作る。リポジトリの直下で
#   python3 articles/2026-12-28-nepparashi-onemore/img/src/make-images.py ゲームのリポジトリ NotoSansJP.ttf
import io, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
G=sys.argv[1].rstrip('/')+'/'; FP=sys.argv[2]
D='articles/2026-12-28-nepparashi-onemore/img/'
def font(size,w='Black'):
    f=ImageFont.truetype(FP,size); f.set_variation_by_name(w); return f
shot=lambda n: Image.open(G+f'store/screenshots/iphone69/{n}.png').convert('RGB')
a=shot('10'); a.save(D+'fig-onemore.png')
# クリアの画面（ストアの紹介画像 11 の右）
shot('11').crop((1452,403,2826,1181)).save(D+'fig-clear.png')
# 前に作った「ととのい道」の画面（907c680 の docs/screenshots.png から、タイトルとロウリュ）
b=Image.open(io.BytesIO(subprocess.check_output(['git','-C',G,'show','907c680:docs/screenshots.png']))).convert('RGB')
t=Image.new('RGB',(576*2+16,432),'white'); t.paste(b.crop((0,0,576,432)),(0,0)); t.paste(b.crop((0,432,576,864)),(592,0))
t.save(D+'fig-totonoi.png')
# 見出し画像 1280×670。右は、熱波師とストーブ、お客さん
navy=(14,21,36); yel=(255,213,74); red=(232,64,48)
W,H=1280,670; AW=640
g=a.crop((1090,300,2090,1096)); sc=H/g.height
g=g.resize((int(g.width*sc),H),Image.NEAREST); g=g.crop((40,0,40+AW,H))
im=Image.new('RGB',(W,H),yel); im.paste(g,(W-AW,0))
d=ImageDraw.Draw(im)
d.polygon([(W-AW,0),(W-AW+80,0),(W-AW,H)],fill=yel)
d.text((50,40),'サウナ経営ゲームに',font=font(52),fill=navy)
d.text((42,150),'ロウリュ',font=font(150),fill=navy)
d.text((42,345),'もう一杯！',font=font(126),fill=red)
d.text((50,592),'熱波師のミニゲームを追加',font=font(42),fill=navy)
im.save(D+'eyecatch.png')
