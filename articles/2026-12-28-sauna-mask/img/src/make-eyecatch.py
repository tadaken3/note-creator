# 見出し画像の案を作る。先に cutout.py で mask-cutout.png を作っておく。リポジトリの直下で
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
# E 紐が写らないところまで、マスクに寄る
def copy(im,ac):
    d=ImageDraw.Draw(im)
    text(d,64,120,'サウナの',fo('zk9',112),ink,-4); text(d,60,250,'新常識',fo('zk9',152),ink,-4)
    d.rectangle([68*K,466*K,116*K,471*K],fill=ac); text(d,68,492,'ベストサウナハットの',fo('zk7',30),ink,1); text(d,68,534,'サウナマスク',fo('zk7',30),ink,1)
im=Image.new('RGB',(W,H),(248,245,238)); pw=660; cw=815; ch=int(cw*670/pw)
im.paste(ph.crop((ph.width-cw-14,425,ph.width-14,425+ch)).resize((pw*K,H),Image.LANCZOS),((1280-pw)*K,0)); copy(im,(214,84,44)); save(im,'E')
# F 紐を外した切り抜き。メッシュ君をマスクの手前に置く（座標は幅2000で見たとき）
full=Image.open(D+'src/mask-cutout.png'); k=full.width/2000
def part(pts,keep=None):
    m=Image.new('L',full.size,0); ImageDraw.Draw(m).polygon([(x*k,y*k) for x,y in pts],fill=255); m=m.filter(ImageFilter.GaussianBlur(1.2))
    g=full.copy(); g.putalpha(ImageChops.multiply(full.getchannel('A'),m)); return g.crop(g.getchannel('A').getbbox())
mask=part([(1156,380),(1500,270),(2000,270),(2000,1360),(1290,1360),(1288,1140),(1262,1020),(1235,880),(1200,700),(1172,540)])
kun=part([(0,250),(560,250),(560,480),(700,660),(752,880),(738,920),(700,924),(655,914),(640,918),(700,975),(742,1015),(772,1055),(784,1100),(764,1142),(715,1158),(640,1154),(604,1160),(596,1200),(596,1260),(588,1340),(566,1420),(520,1460),(0,1460)])
def place(im,g,w,x,y,sh,op):
    g=g.resize((int(w*K),int(g.height*w*K/g.width)),Image.LANCZOS); L=Image.new('L',(W,H),0)
    for dx,dy,bl,o in ((10,24,24,op),(3,6,6,op*.7)):
        l=Image.new('L',(W,H),0); l.paste(g.getchannel('A'),(int((x+dx)*K),int((y+dy)*K))); L=ImageChops.lighter(L,l.filter(ImageFilter.GaussianBlur(bl*K)).point(lambda v:int(v*o)))
    im.paste(Image.new('RGB',(W,H),sh),(0,0),L); im.paste(g,(int(x*K),int(y*K)),g)
im=bg((250,247,240),(232,225,212),.7,.45); place(im,mask,455,775,70,(90,70,50),.42); place(im,kun,270,590,225,(60,45,30),.42); copy(im,(214,84,44)); save(im,'F')
# G 絡まっていた紐を、耳にかける輪の形に描き直す。メッシュ君は右下に置く
import math, random
def strap(im,p,wd):
    pts=[]
    for i in range(1601):
        t=i/1600; u=1-t
        pts.append(tuple(K*(u**3*p[0][j]+3*u*u*t*p[1][j]+3*u*t*t*p[2][j]+t**3*p[3][j]) for j in (0,1)))
    def stroke(w,off=(0,0)):
        l=Image.new('L',(W,H),0); q=ImageDraw.Draw(l); r=w*K/2
        for x,y in pts: q.ellipse([x+off[0]*K-r,y+off[1]*K-r,x+off[0]*K+r,y+off[1]*K+r],fill=255)
        return l
    for off,bl,o in (((8,20),18,.34),((3,6),5,.3)):
        im.paste(Image.new('RGB',(W,H),(90,70,50)),(0,0),stroke(wd,off).filter(ImageFilter.GaussianBlur(bl*K)).point(lambda v:int(v*o)))
    body=stroke(wd); im.paste(Image.new('RGB',(W,H),(17,18,22)),(0,0),body)
    hi=stroke(wd*.3,(-1.6,-1.2)).filter(ImageFilter.GaussianBlur(1.3*K)).point(lambda v:int(v*.5)); im.paste(Image.new('RGB',(W,H),(70,74,86)),(0,0),ImageChops.multiply(hi,body))
    tx=Image.new('L',(W,H),0); q=ImageDraw.Draw(tx)  # 織り目
    for i in range(4,len(pts)-4,5):
        (x0,y0),(x1,y1)=pts[i-2],pts[i+2]; a=math.atan2(y1-y0,x1-x0)+1.05; r=wd*K*.42
        q.line([pts[i][0]-math.cos(a)*r,pts[i][1]-math.sin(a)*r,pts[i][0]+math.cos(a)*r,pts[i][1]+math.sin(a)*r],fill=60,width=K)
    im.paste(Image.new('RGB',(W,H),(96,100,112)),(0,0),ImageChops.multiply(tx.filter(ImageFilter.GaussianBlur(.7)),body))
im=bg((250,247,240),(232,225,212),.7,.45)
strap(im,[(790,158),(560,110),(560,640),(862,572)],12)
place(im,mask,455,775,70,(90,70,50),.42); place(im,kun,205,1058,335,(10,8,6),.6); copy(im,(214,84,44)); save(im,'G')
