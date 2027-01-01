# だれもいないお店の、本文の1枚目と見出し画像を作る。リポジトリの直下で
#   python3 articles/2027-01-01-the-sauna-1-3-0/img/src/make-empty.py NotoSansJP.ttf capture-empty.pyで撮ったフォルダ
import sys
from PIL import Image, ImageDraw, ImageFont
FP, C = sys.argv[1], sys.argv[2].rstrip('/') + '/'
D = 'articles/2027-01-01-the-sauna-1-3-0/img/'
def font(size):
    f = ImageFont.truetype(FP, size); f.set_variation_by_name('Black'); return f
shot = lambda n: Image.open(C + n + '.png').convert('RGB')
big = lambda im, k: im.resize((im.width * k, im.height * k), Image.NEAREST)
big(shot('mountain-clock-01'), 3).save(D + 'fig-watch.png')
# 見出し画像 1280×670。右は、湖畔のお店のサウナ室、水風呂、テントサウナ
navy, yel, red = (14, 21, 36), (255, 213, 74), (232, 64, 48)
W, H, AW = 1280, 670, 660
x, y = 168, 62
g = big(shot('mountain-plain-01').crop((x, y, x + 220, y + 224)), 3).crop((0, 0, AW, H))
im = Image.new('RGB', (W, H), yel); im.paste(g, (W - AW, 0))
d = ImageDraw.Draw(im)
d.polygon([(W - AW, 0), (W - AW + 80, 0), (W - AW, H)], fill=yel)
d.text((50, 50), 'サウナ経営ゲームで', font=font(52), fill=navy)
d.text((46, 165), 'だれもいない', font=font(98), fill=red)
d.text((42, 300), 'サウナを', font=font(148), fill=navy)
d.text((50, 560), '眺められるようにしました', font=font(44), fill=navy)
im.save(D + 'eyecatch.png')
