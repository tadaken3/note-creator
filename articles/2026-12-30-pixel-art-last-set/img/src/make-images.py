# リールの3場面を並べた見出し画像（文字なし）と、本文に貼る外気浴の画像を作る。リポジトリの直下で
#   python3 articles/2026-12-30-pixel-art-last-set/img/src/make-images.py
from PIL import Image
D = 'articles/2026-12-30-pixel-art-last-set/img/'
im = Image.new('RGB', (1280, 670), (14, 16, 24))
# 180×320 の絵から (左, 上, 幅) で切り出して3倍にする（ドットをぼかさない）
left = 0
for i, (x, y, w) in enumerate([(32, 40, 132), (20, 20, 132), (9, 80, 160)]):
    p = Image.open(f'{D}src/scene{i+1}.png').convert('RGB').crop((x, y, x + w, y + 224))
    im.paste(p.resize((w * 3, 672), Image.NEAREST), (left, 0))
    left += w * 3 + 4
im.save(D + 'eyecatch.png', optimize=True)
g = Image.open(D + 'src/scene3.png').convert('RGB').crop((0, 90, 180, 210))
g.resize((1080, 720), Image.NEAREST).save(D + 'fig-gaikiyoku.png', optimize=True)
# 小さく文字を入れた版（リールの字幕と同じく、縁取りのドット文字）
from PIL import ImageDraw, ImageFilter, ImageFont
f = ImageFont.truetype('/usr/share/fonts/opentype/unifont/unifont_jp.otf', 16)
s = '今年最後の、1セット。'
m = Image.new('L', (int(f.getlength(s)) + 4, 22), 0)
ImageDraw.Draw(m).text((2, 2), s, font=f, fill=255)
m = m.point(lambda v: 255 if v > 127 else 0)
o = m.filter(ImageFilter.MaxFilter(3))
size = (m.width * 3, m.height * 3)
pos = ((1280 - size[0]) // 2, 570)
im.paste((22, 18, 26), pos, o.resize(size, Image.NEAREST))
im.paste((255, 246, 222), pos, m.resize(size, Image.NEAREST))
im.save(D + 'eyecatch-text.png', optimize=True)
