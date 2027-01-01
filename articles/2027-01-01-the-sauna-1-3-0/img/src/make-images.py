# 記事の画像を作る。リポジトリの直下で
#   python3 articles/2027-01-01-the-sauna-1-3-0/img/src/make-images.py NotoSansJP.ttf 撮った画面のフォルダ
# ゲームの画面は、先に capture.py で撮る。1枚目と見出し画像は make-empty.py で作る
import sys
from PIL import Image, ImageDraw, ImageFont
FP, C = sys.argv[1], sys.argv[2].rstrip('/') + '/'
D = 'articles/2027-01-01-the-sauna-1-3-0/img/'
def font(size, w='Black'):
    f = ImageFont.truetype(FP, size); f.set_variation_by_name(w); return f
shot = lambda n: Image.open(C + n + '.png').convert('RGB')
big = lambda im, k: im.resize((im.width * k, im.height * k), Image.NEAREST)
big(shot('cleaner').crop((64, 0, 576, 288)), 3).save(D + 'fig-cleaner.png')
# 人ありと人なし（上下）
a, b = big(shot('bath-2'), 3), big(shot('bath-empty-2'), 3)
t = Image.new('RGB', (a.width, a.height * 2 + 18), 'white'); t.paste(a, (0, 0)); t.paste(b, (0, a.height + 18))
t.save(D + 'fig-empty.png')
