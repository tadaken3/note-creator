# 記事の画像を作る。リポジトリの直下で
#   python3 articles/2026-12-26-sauna-passport/img/src/make-images.py ゲームのリポジトリ NotoSansJP.ttf
import sys
from PIL import Image, ImageDraw, ImageFont
G=sys.argv[1].rstrip('/')+'/'; FP=sys.argv[2]
D='articles/2026-12-26-sauna-passport/img/'
def font(size,w='Black'):
    f=ImageFont.truetype(FP,size); f.set_variation_by_name(w); return f
shot=lambda n: Image.open(G+f'store/screenshots/iphone69/{n}.png').convert('RGB')
mock=Image.open(G+'docs/mock/passport_game.png').convert('RGB')
cover=mock.crop((0,0,768,432))
# 表紙
cover.resize((1536,864),Image.NEAREST).save(D+'fig-cover.png')
# 遊び方（ストアの紹介画像 08。上下の余白を切る）
a=shot('08').crop((0,300,2868,1200)); a.resize((1434,450),Image.LANCZOS).save(D+'fig-gacha.png')
# ステッカーのページ（09 の左の画面。見せるのは2枚だけ）
a=shot('09').crop((48,410,1410,1174)); a.save(D+'fig-stickers.png')
# 見出し画像 1280×670
navy=(14,21,36); yel=(255,213,74); red=(232,64,48)
W,H=1280,670; AW=640
g=Image.open(G+'store/creative/search_logo.png').convert('RGB')
sc=max(AW/g.width,H/g.height); g=g.resize((int(g.width*sc)+1,int(g.height*sc)+1),Image.NEAREST)
x0=int((g.width-AW)*0.45); y0=int((g.height-H)*0.6)
im=Image.new('RGB',(W,H),yel); im.paste(g.crop((x0,y0,x0+AW,y0+H)),(W-AW,0))
d=ImageDraw.Draw(im)
d.polygon([(W-AW,0),(W-AW+80,0),(W-AW,H)],fill=yel)
p=cover.crop((249,14,520,408)); p=p.resize((int(p.width*1.42),int(p.height*1.42)),Image.LANCZOS)
im.paste(p,(W-p.width-50,55))
d.text((50,40),'サウナ経営ゲームに',font=font(52),fill=navy)
d.text((44,130),'サウナ',font=font(190),fill=navy)
d.text((44,355),'パスポート',font=font(116),fill=red)
d.text((50,560),'全国のステッカーを集める',font=font(46),fill=navy)
im.save(D+'eyecatch.png')
