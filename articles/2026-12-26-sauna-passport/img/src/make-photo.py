# 本人のサウナパスポートの写真2枚を並べる。画素だけを写すので、位置情報などは残らない。
#   python3 articles/2026-12-26-sauna-passport/img/src/make-photo.py 表紙.jpg 中のページ.jpg
import sys
from PIL import Image, ImageOps
H=1000; out=Image.new('RGB',(1520,H),'white'); x=0
for f in sys.argv[1:3]:
    i=ImageOps.exif_transpose(Image.open(f)).convert('RGB')
    i=ImageOps.fit(i,(750,H),Image.LANCZOS,centering=(0.5,0.45)); out.paste(i,(x,0)); x+=770
out.save('articles/2026-12-26-sauna-passport/img/fig-my-passport.jpg',quality=88)
