# 見出し画像の案を作る（採用はH3）。先に cutout.py と cutout-mask.py で切り抜きを作っておく。リポジトリの直下で
#   python3 articles/2026-12-28-sauna-mask/img/src/make-eyecatch.py フォントのフォルダ 出力先のフォルダ
# フォント（Google Fonts）: zk9/zk7 = Zen Kaku Gothic New 900/700、sm = Shippori Mincho B1 800、of = Outfit 600
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
F,O=sys.argv[1:3]; D='articles/2026-12-28-sauna-mask/img/'
K=2; W,H=1280*K,670*K
fo=lambda n,s: ImageFont.truetype(f'{F}/{n}.ttf',int(s*K))
g0=Image.open(D+'src/mask-cutout.png'); g0=g0.crop(g0.getchannel('A').getbbox())
def bg(c0,c1,cx,cy):
    m=Image.radial_gradient('L').resize((int(W*1.7),int(W*1.7))); m=m.crop((int(W*.85-cx*W),int(W*.85-cy*H),int(W*.85-cx*W)+W,int(W*.85-cy*H)+H))
    return Image.composite(Image.new('RGB',(W,H),c1),Image.new('RGB',(W,H),c0),m)
def product(im,w,x,y,sh,op,rot=0):
    g=g0.resize((int(w*K),int(g0.height*w*K/g0.width)),Image.LANCZOS)
    if rot: g=g.rotate(rot,expand=True,resample=Image.BICUBIC)
    a=g.getchannel('A'); L=Image.new('L',(W,H),0)
    for dx,dy,bl,o in ((10,26,26,op),(3,7,7,op*.7)):
        l=Image.new('L',(W,H),0); l.paste(a,(int((x+dx)*K),int((y+dy)*K))); l=l.filter(ImageFilter.GaussianBlur(bl*K)).point(lambda v:int(v*o)); L=ImageChops.lighter(L,l)
    im.paste(Image.new('RGB',(W,H),sh),(0,0),L); im.paste(g,(int(x*K),int(y*K)),g)
def text(d,x,y,s,f,c,sp=0):
    for ch in s: d.text((x*K,y*K),ch,font=f,fill=c); x+=d.textlength(ch,font=f)/K+sp
def save(im,n): im.resize((1280,670),Image.LANCZOS).save(f'{O}/{n}.png')
# A 生成りの地に大きいゴシック
im=bg((250,247,240),(232,225,212),.7,.45); product(im,700,566,165,(90,70,50),.42); d=ImageDraw.Draw(im); ink=(28,28,30)
text(d,64,120,'サウナの',fo('zk9',112),ink,-4); text(d,60,250,'新常識',fo('zk9',152),ink,-4)
d.rectangle([68*K,466*K,116*K,471*K],fill=(214,84,44)); text(d,68,492,'ベストサウナハットの',fo('zk7',30),ink,1); text(d,68,534,'サウナマスク',fo('zk7',30),ink,1)
save(im,'A')
# B サウナの熱を思わせる赤茶に明朝
im=bg((226,112,66),(176,66,36),.7,.45); product(im,700,566,165,(70,18,6),.55); d=ImageDraw.Draw(im); w=(255,247,236)
text(d,62,112,'サウナの',fo('sm',112),w,-4); text(d,58,240,'新常識',fo('sm',152),w,-4)
d.rectangle([68*K,466*K,116*K,469*K],fill=w); text(d,68,492,'ベストサウナハットの',fo('zk7',30),w,1); text(d,68,534,'サウナマスク',fo('zk7',30),w,1)
save(im,'B')
# C メッシュ君の黄色。文字は墨1色
im=bg((250,232,142),(240,212,96),.7,.45); product(im,700,566,165,(110,80,10),.42); d=ImageDraw.Draw(im)
text(d,64,120,'サウナの',fo('zk9',112),ink,-4); text(d,60,250,'新常識',fo('zk9',152),ink,-4)
d.rectangle([68*K,466*K,116*K,471*K],fill=ink); text(d,68,492,'ベストサウナハットの',fo('zk7',30),ink,1); text(d,68,534,'サウナマスク',fo('zk7',30),ink,1)
save(im,'C')
# D 切り抜かず、マスクに寄った写真を右に大きく置く
im=Image.new('RGB',(W,H),(248,245,238)); ph=Image.open(D+'fig-mask.jpg').convert('RGB'); pw=700
cw=1130; ch=int(cw*670/pw); im.paste(ph.crop((ph.width-cw,270,ph.width,270+ch)).resize((pw*K,H),Image.LANCZOS),((1280-pw)*K,0)); d=ImageDraw.Draw(im)
text(d,64,120,'サウナの',fo('zk9',112),ink,-4); text(d,60,250,'新常識',fo('zk9',152),ink,-4)
d.rectangle([68*K,466*K,116*K,471*K],fill=(214,84,44)); text(d,68,492,'ベストサウナハットの',fo('zk7',30),ink,1); text(d,68,534,'サウナマスク',fo('zk7',30),ink,1)
save(im,'D')
# H 撮り直した写真のマスク（紐は実物）と、メッシュ君の切り抜き。どちらも描き足していない
def copy(im,ac):
    d=ImageDraw.Draw(im)
    text(d,64,120,'サウナの',fo('zk9',112),ink,-4); text(d,60,250,'新常識',fo('zk9',152),ink,-4)
    d.rectangle([68*K,466*K,116*K,471*K],fill=ac); text(d,68,492,'ベストサウナハットの',fo('zk7',30),ink,1); text(d,68,534,'サウナマスク',fo('zk7',30),ink,1)
def place(im,g,w,x,y,sh,op):
    g=g.resize((int(w*K),int(g.height*w*K/g.width)),Image.LANCZOS); L=Image.new('L',(W,H),0)
    for dx,dy,bl,o in ((10,24,24,op),(3,6,6,op*.7)):
        l=Image.new('L',(W,H),0); l.paste(g.getchannel('A'),(int((x+dx)*K),int((y+dy)*K))); L=ImageChops.lighter(L,l.filter(ImageFilter.GaussianBlur(bl*K)).point(lambda v:int(v*o)))
    im.paste(Image.new('RGB',(W,H),sh),(0,0),L); im.paste(g,(int(x*K),int(y*K)),g)
full=Image.open(D+'src/mask-cutout.png'); k=full.width/2000
m=Image.new('L',full.size,0); ImageDraw.Draw(m).polygon([(x*k,y*k) for x,y in [(0,250),(560,250),(560,480),(664,640),(700,715),(722,790),(745,880),(736,918),(700,922),(655,912),(612,900),(690,985),(730,1022),(766,1058),(784,1100),(764,1142),(715,1158),(640,1154),(604,1160),(596,1200),(596,1260),(588,1340),(566,1420),(520,1460),(0,1460)]],fill=255)
kun=full.copy(); kun.putalpha(ImageChops.multiply(full.getchannel('A'),m.filter(ImageFilter.GaussianBlur(1.2)))); kun=kun.crop(kun.getchannel('A').getbbox())
mk=Image.open(D+'src/mask-strap-cutout.png'); mk=mk.crop(mk.getchannel('A').getbbox())
im=bg((250,247,240),(232,225,212),.7,.45); place(im,mk,690,560,35,(90,70,50),.42); place(im,kun,200,630,345,(90,70,50),.42); copy(im,(214,84,44)); save(im,'H')
# Hの色ちがい。H1 クリーム、H2 カスタード（C案の色）、H3 影のない平らな生成り（D案の色）
for n,c0,c1,sh in (('H1',(255,248,224),(250,234,192),(120,90,30)),('H2',(250,232,142),(240,212,96),(110,80,10)),('H3',(248,245,238),(248,245,238),(90,70,50))):
    im=bg(c0,c1,.7,.45); place(im,mk,690,560,35,sh,.40); place(im,kun,200,630,345,sh,.40); copy(im,ink if n=='H2' else (214,84,44)); save(im,n)
