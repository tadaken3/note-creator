# 記事の画像を作る。リポジトリの直下で
#   python3 articles/2026-12-26-sauna-passport/img/src/make-images.py ゲームのリポジトリ NotoSansJP.ttf
import sys
from PIL import Image, ImageDraw, ImageFont
G=sys.argv[1].rstrip('/')+'/'; FP=sys.argv[2]
D='articles/2026-12-26-sauna-passport/img/'
def font(size,w='Black'):
    f=ImageFont.truetype(FP,size); f.set_variation_by_name(w); return f
shot=lambda n: Image.open(G+f'store/screenshots/iphone69/{n}.png').convert('RGB')
mock=Image.open(G+'docs/mock/passport_game.png').convert('RGB')
cover=mock.crop((0,0,768,432))
# 表紙
cover.resize((1536,864),Image.NEAREST).save(D+'fig-cover.png')
# 遊び方（ストアの紹介画像 08。上下の余白を切る）
a=shot('08').crop((0,300,2868,1200)); a.resize((1434,450),Image.LANCZOS).save(D+'fig-gacha.png')
# ステッカーのページ（09 の左の画面。見せるのは2枚だけ）
a=shot('09').crop((48,410,1410,1174)); a.save(D+'fig-stickers.png')
# 見出し画像 1280×670
navy=(14,21,36); yel=(255,213,74); red=(232,64,48)
W,H=1280,670; AW=640
g=Image.open(G+'store/creative/search_logo.png').convert('RGB')
sc=max(AW/g.width,H/g.height); g=g.resize((int(g.width*sc)+1,int(g.height*sc)+1),Image.NEAREST)
x0=int((g.width-AW)*0.45); y0=int((g.height-H)*0.6)
im=Image.new('RGB',(W,H),yel); im.paste(g.crop((x0,y0,x0+AW,y0+H)),(W-AW,0))
d=ImageDraw.Draw(im)
d.polygon([(W-AW,0),(W-AW+80,0),(W-AW,H)],fill=yel)
from collections import deque
def cut(box):  # ページの地の色を抜いて、いちばん大きいかたまり（ステッカー）だけ残す
    c=a.crop(box); w,h=c.size; px=c.load(); bg=(255,246,232)
    ok=[[max(abs(px[x,y][i]-bg[i]) for i in range(3))>8 for x in range(w)] for y in range(h)]
    best=[]; seen=set()
    for y in range(h):
        for x in range(w):
            if ok[y][x] and (x,y) not in seen:
                q=deque([(x,y)]); seen.add((x,y)); comp=[]
                while q:
                    u,v=q.popleft(); comp.append((u,v))
                    for n in ((u+1,v),(u-1,v),(u,v+1),(u,v-1)):
                        if 0<=n[0]<w and 0<=n[1]<h and ok[n[1]][n[0]] and n not in seen: seen.add(n); q.append(n)
                if len(comp)>len(best): best=comp
    m=Image.new('L',(w,h),0); mp=m.load()
    for q in best: mp[q]=255
    c=c.convert('RGBA'); c.putalpha(m); return c.crop(m.getbbox())
def put(st,wid,ang,pos):
    st=st.resize((wid,int(st.height*wid/st.width)),Image.LANCZOS).rotate(ang,expand=True,resample=Image.BICUBIC)
    im.paste(st,pos,st)
put(cut((330,385,674,640)),430,-6,(815,335)); put(cut((60,330,330,638)),330,7,(735,20))
d.text((50,40),'サウナ経営ゲームに',font=font(52),fill=navy)
d.text((44,150),'ステッカー',font=font(118),fill=navy)
d.text((40,290),'集め',font=font(230),fill=red)
d.text((50,582),'ガチャで集める全国のサウナ',font=font(42),fill=navy)
im.save(D+'eyecatch.png')
