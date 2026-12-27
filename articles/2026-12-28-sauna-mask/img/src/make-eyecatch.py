# 見出し画像を作る。リポジトリの直下で
#   python3 articles/2026-12-28-sauna-mask/img/src/make-eyecatch.py NotoSansJP-Black.ttf
import sys
from PIL import Image, ImageDraw, ImageFont
D='articles/2026-12-28-sauna-mask/img/'
font=lambda n: ImageFont.truetype(sys.argv[1],n)
W,H=1280,670; navy=(14,21,36); yel=(255,213,74); red=(232,64,48)
im=Image.new('RGB',(W,H),yel)
g=Image.open(D+'fig-mask.jpg').convert('RGB')
AW=600; sc=max(AW/g.width,H/g.height)
g=g.resize((round(g.width*sc),round(g.height*sc)),Image.LANCZOS)
x=g.width-AW-10
im.paste(g.crop((x,0,x+AW,H)),(W-AW,0))
d=ImageDraw.Draw(im)
d.text((48,60),'サウナの',font=font(100),fill=navy)
d.text((44,180),'新常識',font=font(196),fill=red)
d.text((46,425),'サウナマスク',font=font(100),fill=navy)
d.text((50,585),'Ken.T ｜ THE SAUNA開発者',font=font(36),fill=navy)
im.save(D+'eyecatch.png')
