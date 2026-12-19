# SNSでもらった反応の画面写真を、名前とアイコン、いいねや返信の数をぼかして1枚に並べる
# リポジトリの直下で python3 articles/2026-12-19-maker-kodawari-with-ai/img/src/make-reactions.py
from PIL import Image, ImageFilter, ImageDraw
D='articles/2026-12-19-maker-kodawari-with-ai/img/'
SRC='/tmp/claude-0/s/735588363923/scratchpad/reactions/'  # ぼかす前の画面写真。名前が写っているのでリポジトリには置かない
def blur(im,boxes,k=8):
    for b in boxes:
        r=im.crop(b); w,h=r.size
        r=r.resize((max(1,w//k),max(1,h//k)),Image.BILINEAR).resize((w,h),Image.BILINEAR).filter(ImageFilter.GaussianBlur(k*0.75))
        im.paste(r,b)
    return im
x=blur(Image.open(SRC+'reaction-x.png').convert('RGB'),
       [(0,574,42,620),(42,574,232,599),      # 返信した人のアイコンと名前
        (36,544,75,572),(255,544,295,572)])   # 返信といいねの数
g=blur(Image.open(SRC+'reaction-instagram.png').convert('RGB'),
       [(352,336,394,380),(402,340,479,364),    # コメントした人のアイコンと名前
        (350,482,450,510)])   # いいねの数
# コミュニティのスレッド。本人の本名と写真も写っているので、全員のアイコン・名前・宛名をぼかす
c=blur(Image.open(SRC+'reaction-community.png').convert('RGB'),
       [(38,360,170,500),(38,1318,170,1460),(38,1922,170,2064),      # アイコン
        (188,390,400,458),(188,1345,566,1418),(188,1950,400,2022),   # 名前
        (188,1424,428,1494),(188,2026,575,2100)],k=24)               # 宛名（@名前）
T=205; c=c.crop((0,T,1179,2248)); sc=x.height/c.height
c=c.resize((round(c.width*sc),x.height),Image.LANCZOS)
pad=40; W=pad*3+x.width+c.width; H=pad*3+x.height+g.height
im=Image.new('RGB',(W,H),(14,21,36))
px,cx,gx,gy=pad,pad*2+x.width,0,pad*2+x.height
gx=(W-g.width)//2
im.paste(x,(px,pad)); im.paste(c,(cx,pad)); im.paste(g,(gx,gy))
# もらったコメントを黄色い枠で囲む
d=ImageDraw.Draw(im)
def frame(x0,y0,x1,y1): d.rounded_rectangle([x0,y0,x1,y1],radius=10,outline=(255,213,74),width=4)
frame(px+2,pad+571,px+x.width-3,pad+633)                      # X の返信
frame(cx+6,pad+(1305-T)*sc,cx+c.width-6,pad+(1880-T)*sc)      # コミュニティの返信
frame(gx+344,gy+328,gx+g.width-3,gy+404)                      # Instagram のコメント
im.save(D+'fig-reactions.png'); print(im.size)
