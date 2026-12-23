# 前とあとの画面を縦に並べた図を作る。リポジトリの直下で
#   python3 articles/2026-12-19-remove-buttons-better-game/img/src/make-before-after.py
# 画面の数字は、撮るために入れた見本の店のもの。画面は、ゲームのリポジトリの古いコミットを作業ツリーにして shot.py / save_shot.py で撮ったもの（img/src/shots/）
#   研修: 7519f76 の1つ前 6d6f5e7（前）と 406dedf（あと）を tut_shot.py で
#   客層: e644897 の1つ前の「方針」（前）と、e644897 の客層の内わけ（あと）  セーブ: 86d6dc8 の1つ前（前）と 0048c21（あと）
from PIL import Image, ImageDraw, ImageFont
FP='/tmp/claude-0/s/735588363923/scratchpad/fonts/NotoSansJP.ttf'
D='articles/2026-12-19-remove-buttons-better-game/img/'
S=D+'src/shots/'
def font(size,w='Bold'):
    f=ImageFont.truetype(FP,size); f.set_variation_by_name(w); return f
bg=(14,21,36); white=(245,247,250); gray=(150,160,180); yel=(255,213,74)
def load(f,cr=None):
    im=Image.open(S+f).convert('RGB')
    return im.crop(cr) if cr else im
def label(d,x,y,tag,text):
    tw=d.textlength(tag,font=font(46,'Black'))
    d.rounded_rectangle((x,y,x+tw+40,y+72),radius=14,fill=yel)
    d.text((x+20,y+36),tag,font=font(46,'Black'),fill=bg,anchor='lm')
    d.text((x+tw+64,y+36),text,font=font(44,'Bold'),fill=white,anchor='lm')
def fig(out,title,before,after,crop=None,first=None):
    """前とあとを左右に並べる。first があれば、その上に1枚を全幅で置く。
    before / after / first: (ファイル, 札, 説明) か (ファイル, 札, 説明, 切り抜き)"""
    pad,gap=40,80
    pick=lambda r:load(r[0],r[3] if len(r)>3 else crop)
    b,a=pick(before),pick(after)
    W=pad*2+b.width+gap+a.width
    top=pick(first) if first else None
    H=150+(top.height+90+40 if top else 0)+90+max(b.height,a.height)+50
    c=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(c)
    d.text((pad,44),title,font=font(60,'Black'),fill=white)
    y=150
    if top:
        x=(W-top.width)//2
        label(d,x,y,first[1],first[2]); c.paste(top,(x,y+90)); y+=90+top.height+40
    label(d,pad,y,before[1],before[2]); label(d,pad+b.width+gap,y,after[1],after[2])
    y+=90; c.paste(b,(pad,y)); c.paste(a,(pad+b.width+gap,y))
    mx=pad+b.width+gap//2; my=y+b.height//2   # 前からあとへの矢じるし
    d.polygon([(mx-22,my-38),(mx+28,my),(mx-22,my+38)],fill=yel)
    c.save(D+out); print(out,c.size)
fig('fig-policy.png','客層を選ぶボタンを消した',
    ('e644897p-方針.png','前','客層を「−」「＋」で選んでいた'),
    ('e644897-方針_guests.png','あと','客層ごとの★を見られるように'),
    crop=(0,60,1024,510))
fig('fig-save.png','注意書きより、消えない作りに',
    ('86d6dc8p-title_confirm.png','前','「はじめから」でいまの店が消えた'),
    ('0048c21-slots.png','あと','お店を3つまで残せる'))
fig('fig-tutorial.png','チュートリアルで押せる所をしぼった',
    ('6d6f5e7-expand_panel.png','前','枠がロッカーのカードをかこんだ'),
    ('406dedf-expand_block.png','あと','枠の外は押せない'))
red=(244,114,128); card=(36,48,72); line=(44,58,84)
def chapters(out):
    """研修の章を、前の13章とあとの8章で並べて、図の下に足す（406dedf で消した5章に線）"""
    top=Image.open(D+out).convert('RGB'); W=top.width; pad=40
    names=['ようこそ','目標','お客さん','ととのう','速さ','口コミ\n待ち','外気浴','建てる','損益','毎月の\n費用','清掃','ムシュラン','おしまい']
    cut={'速さ','口コミ\n待ち','損益','毎月の\n費用','ムシュラン'}
    g,ch=12,104; cw=(W-pad*2-g*12)//13
    H=130+2*(ch+110)+20
    c=Image.new('RGB',(W,top.height+H),bg); c.paste(top,(0,0)); d=ImageDraw.Draw(c)
    y=top.height+20
    d.text((pad,y),'章の数も、13章から8章に',font=font(60,'Black'),fill=white)
    for row,(tag,lst) in enumerate((('前 13章',names),('あと 8章',[n for n in names if n not in cut]))):
        yy=y+180+row*(ch+110)
        d.text((pad,yy-14),tag,font=font(44,'Black'),fill=yel if row else gray,anchor='ld')
        for k,n in enumerate(lst):
            x=pad+k*(cw+g); gone=row==0 and n in cut
            d.rounded_rectangle((x,yy,x+cw,yy+ch),radius=12,fill=bg if gone else card,outline=line if gone else (yel if row else line),width=3)
            fs=36
            while max(d.textlength(l,font=font(fs,'Bold')) for l in n.split('\n'))>cw-14: fs-=1   # 長い章名は字を小さく
            if '\n' in n: fs=32
            d.multiline_text((x+cw//2,yy+ch//2),n,font=font(fs,'Bold'),align='center',spacing=2,fill=gray if gone else white,anchor='mm')
            if gone: d.line([(x+10,yy+ch//2),(x+cw-10,yy+ch//2)],fill=red,width=4)
    c.save(D+out); print(out,c.size)
chapters('fig-tutorial.png')
