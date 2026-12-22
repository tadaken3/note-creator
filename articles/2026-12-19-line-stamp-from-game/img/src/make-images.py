# 見出し画像と本文の図。リポジトリの直下で python3 articles/2026-12-19-line-stamp-from-game/img/src/make-images.py
# stamps-v2.webp は販売中の案（本人が送った24個の一覧）。game-nushi.png は tadaken3/the-sauna の docs/mock/incident_nushi.png
from PIL import Image, ImageDraw, ImageFont
FP='/tmp/claude-0/s/735588363923/scratchpad/fonts/NotoSansJP.ttf'
D='articles/2026-12-19-line-stamp-from-game/img/'
def font(size,w='Bold'):
    f=ImageFont.truetype(FP,size); f.set_variation_by_name(w); return f
bg=(14,21,36); white=(245,247,250); acc=(255,213,74); blue=(132,164,214)
sheet=Image.open(D+'src/stamps-v2.webp').convert('RGB')
CW,CH=sheet.width/4,sheet.height/6
def cell(col,row,m=8):
    return sheet.crop((int(col*CW+m),int(row*CH+m),int((col+1)*CW-m),int((row+1)*CH-m)))

# 24個の一覧
s=sheet.resize((1100,int(sheet.height*1100/sheet.width)),Image.LANCZOS)
im=Image.new('RGB',(1280,s.height+180),bg); d=ImageDraw.Draw(im)
d.text((640,70),'LINEスタンプ「サウナーの毎日(ドット絵)」の24個',font=font(46,'Black'),fill=white,anchor='mm')
im.paste(s,(90,140)); im.save(D+'fig-stamps.png'); print('fig-stamps',im.size)

# ゲームの一枚絵から、スタンプへ
g=Image.open(D+'src/game-nushi.png').convert('RGB').crop((330,100,1590,680))
g=g.resize((760,int(g.height*760/g.width)),Image.LANCZOS)
st=cell(0,5).resize((340,int(cell(0,5).height*340/cell(0,5).width)),Image.LANCZOS)
W=40+g.width+90+st.width+40; H=130+70+max(g.height,st.height)+50
im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
d.text((40,40),'ゲームの一枚絵が、そのままスタンプに',font=font(50,'Black'),fill=white)
d.text((40,140),'ゲームの「珍客あらわる」',font=font(34,'Bold'),fill=acc)
d.text((40+g.width+90,140),'スタンプ',font=font(34,'Bold'),fill=acc)
y=200; im.paste(g,(40,y)); im.paste(st,(40+g.width+90,y+(g.height-st.height)//2))
mx=40+g.width+45; my=y+g.height//2
d.polygon([(mx-20,my-34),(mx+26,my),(mx-20,my+34)],fill=acc)
im.save(D+'fig-from-game.png'); print('fig-from-game',im.size)

# 見出し画像（1280×670）: 右にスタンプを6個、左にタイトル
W,H=1280,670
im=Image.new('RGB',(W,H),blue); d=ImageDraw.Draw(im)
picks=[(1,1),(1,2),(0,4),(2,3),(3,0),(2,4)]
cw=232
for k,(c_,r_) in enumerate(picks):
    c=cell(c_,r_); c=c.resize((cw,int(c.height*cw/c.width)),Image.LANCZOS)
    im.paste(c,(W-2*cw-50+(k%2)*(cw+10),20+(k//2)*(c.height+12)))
d.rectangle((0,0,770,H),fill=bg)
def t(xy,text,f,fill): d.text(xy,text,font=f,fill=fill)
t((60,90),'サウナ経営ゲームのドット絵で',font(40,'Bold'),white)
t((52,180),'THE SAUNAの',font(90,'Black'),white)
t((52,310),'LINEスタンプ',font(100,'Black'),acc)
t((56,450),'を作りました',font(60,'Black'),white)
t((60,590),'Ken.T ｜ THE SAUNA開発者',font(30,'Bold'),white)
im.save(D+'eyecatch.png'); print('eyecatch',im.size)
