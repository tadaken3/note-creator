# 本人のサウナパスポートの、中のページの写真を切り出す。画素だけを写すので、位置情報などは残らない。
#   python3 articles/2026-12-26-sauna-passport/img/src/make-photo.py 中のページ.jpg
import sys
from PIL import Image, ImageOps
i=ImageOps.exif_transpose(Image.open(sys.argv[1])).convert('RGB')
w,h=i.size; i=i.crop((0,int(h*.05),w,int(h*.83))).resize((1200,int(1200*h*.78/w)),Image.LANCZOS)
out=Image.new('RGB',i.size); out.paste(i)
out.save('articles/2026-12-26-sauna-passport/img/fig-my-passport.jpg',quality=88)
