# ロッカーが閉じた画面と開いた画面を並べる（どちらも直す前の「客なし」）。リポジトリの直下で
#   python3 articles/2027-01-01-the-sauna-1-3-0/img/src/make-locker.py capture-locker.pyで撮ったフォルダ
import sys
from PIL import Image, ImageDraw
C = sys.argv[1].rstrip('/') + '/'
k, box = 6, (262, 22, 422, 132)
w, h = (box[2] - box[0]) * k, (box[3] - box[1]) * k
t = Image.new('RGB', (w * 2 + 18, h), 'white')
for i, n in enumerate(('off-01', 'off-02')):
    im = Image.open(C + n + '.png').convert('RGB').crop(box).resize((w, h), Image.NEAREST)
    d = ImageDraw.Draw(im)   # ロッカーの場所を黄色い枠で示す
    d.rectangle([(348 - box[0]) * k, (70 - box[1]) * k, (394 - box[0]) * k, (122 - box[1]) * k], outline=(255, 213, 74), width=8)
    t.paste(im, (i * (w + 18), 0))
t.save('articles/2027-01-01-the-sauna-1-3-0/img/fig-locker.png')
