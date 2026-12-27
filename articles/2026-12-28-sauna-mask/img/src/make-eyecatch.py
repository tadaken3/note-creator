# 見出し画像を作る。先に cutout.py で mask-cutout.png を作っておく。リポジトリの直下で
#   python3 articles/2026-12-28-sauna-mask/img/src/make-eyecatch.py NotoSansJP-Black.ttf
import sys
from PIL import Image, ImageDraw, ImageFont
D='articles/2026-12-28-sauna-mask/img/'
font=lambda n: ImageFont.truetype(sys.argv[1],n)
W,H=1280,670; navy=(14,21,36); yel=(255,213,74); red=(232,64,48)
im=Image.new('RGB',(W,H),yel)
g=Image.open(D+'src/mask-cutout.png'); g=g.crop(g.getchannel('A').getbbox())
g=g.resize((660,round(g.height*660/g.width)),Image.LANCZOS)
im.paste(g,(W-660-8,H-g.height),g)
d=ImageDraw.Draw(im)
d.text((48,60),'サウナの',font=font(92),fill=navy)
d.text((44,175),'新常識',font=font(180),fill=red)
d.text((46,415),'サウナマスク',font=font(92),fill=navy)
d.text((50,585),'Ken.T ｜ THE SAUNA開発者',font=font(36),fill=navy)
im.save(D+'eyecatch.png')
