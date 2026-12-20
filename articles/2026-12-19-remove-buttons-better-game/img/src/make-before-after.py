# 前とあとの画面を縦に並べた図を作る。リポジトリの直下で
#   python3 articles/2026-12-19-remove-buttons-better-game/img/src/make-before-after.py
# 画面の数字は、撮るために入れた見本の店のもの。画面は、ゲームのリポジトリの古いコミットを作業ツリーにして shot.py / save_shot.py で撮ったもの（img/src/shots/）
#   客層: e644897 の1つ前（前）と e644897（あと）  セーブ: 86d6dc8 の1つ前（前）と 0048c21（あと）
from PIL import Image, ImageDraw, ImageFont
FP='/tmp/claude-0/s/735588363923/scratchpad/fonts/NotoSansJP.ttf'
D='articles/2026-12-19-remove-buttons-better-game/img/'
S=D+'src/shots/'
def font(size,w='Bold'):
    f=ImageFont.truetype(FP,size); f.set_variation_by_name(w); return f
bg=(14,21,36); white=(245,247,250); gray=(150,160,180); yel=(255,213,74)
def fig(out,title,rows,crop=None):
    # rows: (ファイル, 札, 説明) か (ファイル, 札, 説明, 切り抜き)
    pad=40; W=1024+pad*2
    ims=[]
    for row in rows:
        f,tag,label=row[:3]; cr=row[3] if len(row)>3 else crop
        im=Image.open(S+f).convert('RGB')
        if cr: im=im.crop(cr)
        ims.append((im,tag,label))
    H=110+sum(im.height+80 for im,_,_ in ims)+30
    c=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(c)
    d.text((pad,40),title,font=font(38,'Black'),fill=white)
    y=110
    for im,tag,label in ims:
        tw=d.textlength(tag,font=font(30,'Black'))
        d.rounded_rectangle((pad,y,pad+tw+32,y+50),radius=10,fill=yel)
        d.text((pad+16,y+25),tag,font=font(30,'Black'),fill=bg,anchor='lm')
        d.text((pad+tw+52,y+25),label,font=font(30,'Bold'),fill=white,anchor='lm')
        y+=66; c.paste(im,(pad,y)); y+=im.height+14
    c.save(D+out); print(out,c.size)
fig('fig-policy.png','客層を選ぶボタンを消した',
    [('e644897p-方針_guests.png','まず','先月のお客さんを、客層ごとに見られるようにした',(0,60,1024,510)),
     ('e644897p-方針.png','前','客層の方針を「−」「＋」で選んでいた'),
     ('e644897-方針.png','あと','客層は店の中身で決まり、見るだけになった')],crop=(0,60,1024,320))
fig('fig-save.png','注意書きより、消えない作りに',
    [('86d6dc8p-title_confirm.png','前','「はじめから」を押すと、いまの店が消えていた'),
     ('0048c21-slots.png','あと','お店を3つまで残せるようにした')])
