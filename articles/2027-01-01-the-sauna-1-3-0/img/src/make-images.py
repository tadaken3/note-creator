# 記事の画像を作る。リポジトリの直下で
#   python3 articles/2027-01-01-the-sauna-1-3-0/img/src/make-images.py NotoSansJP.ttf 撮った画面のフォルダ
# ゲームの画面は、先に capture.py で撮る
import sys
from PIL import Image, ImageDraw, ImageFont
FP, C = sys.argv[1], sys.argv[2].rstrip('/') + '/'
D = 'articles/2027-01-01-the-sauna-1-3-0/img/'
def font(size, w='Black'):
    f = ImageFont.truetype(FP, size); f.set_variation_by_name(w); return f
shot = lambda n: Image.open(C + n + '.png').convert('RGB')
big = lambda im, k: im.resize((im.width * k, im.height * k), Image.NEAREST)
big(shot('clock-3'), 3).save(D + 'fig-watch.png')
big(shot('cleaner').crop((64, 0, 576, 288)), 3).save(D + 'fig-cleaner.png')
# 人ありと人なし（上下）
a, b = big(shot('bath-2'), 3), big(shot('bath-empty-2'), 3)
t = Image.new('RGB', (a.width, a.height * 2 + 18), 'white'); t.paste(a, (0, 0)); t.paste(b, (0, a.height + 18))
t.save(D + 'fig-empty.png')
# 見出し画像 1280×670
navy, yel, red = (14, 21, 36), (255, 213, 74), (232, 64, 48)
W, H, AW = 1280, 670, 640
g = shot('watch-3').crop((150, 10, 425, 288)); s = 3
g = big(g, s).crop((60, 60, 60 + AW, 60 + H))
im = Image.new('RGB', (W, H), yel); im.paste(g, (W - AW, 0))
d = ImageDraw.Draw(im)
d.polygon([(W - AW, 0), (W - AW + 80, 0), (W - AW, H)], fill=yel)
d.text((50, 50), 'サウナ経営ゲームに', font=font(52), fill=navy)
d.text((44, 160), 'サウナを', font=font(140), fill=navy)
d.text((44, 335), '眺める', font=font(180), fill=red)
d.text((50, 592), 'だけのモードができました', font=font(42), fill=navy)
im.save(D + 'eyecatch.png')
