# 見出し画像と、本文の表の画像を作る（noteのエディタには表の機能がないため）
# リポジトリの直下で python3 articles/2026-12-19-remove-buttons-better-game/img/src/make-figs.py
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
FP='/tmp/claude-0/s/735588363923/scratchpad/fonts/NotoSansJP.ttf'  # Noto Sans JP（可変フォント）
D='articles/2026-12-19-remove-buttons-better-game/img/'
def font(size,w='Bold'):
    f=ImageFont.truetype(FP,size); f.set_variation_by_name(w); return f
bg=(14,21,36); line=(44,58,84); white=(245,247,250); gray=(150,160,178)
acc=(255,213,74); green=(52,211,153)

def table(path,title,cols,rows,widths,hi=None,note=None):
    W=1280; pad=56; rh=92; th=72; top=130
    H=top+th+rh*len(rows)+(88 if note else 50)
    im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
    d.text((pad,48),title,font=font(36,'Black'),fill=white)
    xs=[pad]
    for w in widths: xs.append(xs[-1]+w)
    y=top
    for i,c in enumerate(cols):
        d.text((xs[i]+20,y+th/2),c,font=font(26,'Bold'),fill=gray,anchor='lm')
    y+=th; d.line([(pad,y),(xs[-1],y)],fill=gray,width=2)
    for r,row in enumerate(rows):
        for i,c in enumerate(row):
            on = hi and hi(r,i)
            d.text((xs[i]+20,y+rh/2),c,font=font(32,'Black' if on else 'Bold'),fill=acc if on else white,anchor='lm')
        y+=rh; d.line([(pad,y),(xs[-1],y)],fill=line,width=2)
    if note: d.text((pad,y+26),note,font=font(30,'Medium'),fill=gray)
    im.save(D+path); print(path,im.size)

table('fig-restock.png','グッズの自動補充で試した3つの案',['案','試してどうだったか'],
      [['売り切れたら自動で補充','損のしようがなく、遊びが消える'],
       ['届くまで1週間の罰を足す','後付け感が強い'],
       ['在庫があっても毎月かならず届く','量を読む悩みが残る']],
      [560,608],hi=lambda r,i:r==2,note='最後に残ったのは、いちばん単純な3つ目')
# 3つの案の表の下に、いまのグッズの画面（ゲームの main 89e22f9 の説明書用の画面）を、印をつけて足す
def goods_shot(fig,shot):
    from PIL import Image as I
    top=I.open(D+fig).convert('RGB')
    X0,Y0,X1,Y1,K=0,124,620,260,2          # 画面（1024×576）の切り抜きと、拡大の倍率（ドットがにじまないよう整数）
    sh=I.open(D+'src/shots/'+shot).convert('RGB').crop((X0,Y0,X1,Y1))
    sh=sh.resize((sh.width*K,sh.height*K),I.NEAREST)
    marks=[((205,130,615,180),'1','仕入れる量は「少なめ・ふつう・大量」から選ぶ'),
           ((84,226,180,258),None,None),((284,226,496,258),'2','在庫が残っていても、来月の分が届く')]
    W=top.width; pad=56; sx=(W-sh.width)//2
    H=top.height+90+sh.height+40+2*64+30
    c=I.new('RGB',(W,H),bg); c.paste(top,(0,0)); d=ImageDraw.Draw(c); y=top.height
    d.text((pad,y+20),'いまの仕入れの画面',font=font(40,'Black'),fill=white)
    y+=90; c.paste(sh,(sx,y))
    def circle(cx,cy,n,r=26):
        d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=acc); d.text((cx,cy),n,font=font(32,'Black'),fill=bg,anchor='mm')
    for (x0,y0,x1,y1),n,_ in marks:
        bx0,by0=sx+(x0-X0)*K,y+(y0-Y0)*K; bx1,by1=sx+(x1-X0)*K,y+(y1-Y0)*K
        d.rounded_rectangle((bx0-6,by0-6,bx1+6,by1+6),radius=12,outline=acc,width=6)
        if n: circle(bx0-2,by0-4,n)
    y+=sh.height+40
    for _,n,text in marks:
        if not text: continue
        circle(pad+26,y+26,n); d.text((pad+70,y+26),text,font=font(36,'Bold'),fill=white,anchor='lm'); y+=64
    c.save(D+fig); print(fig,c.size)
goods_shot('fig-restock.png','89e22f9-manage_goods.png')
table('fig-tutorial.png','チュートリアルの白い枠のずれ',['','最初のやり方','変えたあと'],
      [['直し方','ずれを1つずつ直す','押せる所をしぼる'],
       ['確認','スクショ36枚','枠の外を150回ずつ押す'],
       ['章の数','13章','8章']],
      [220,440,508],hi=lambda r,i:i==2)
# 見出し画像は make-eyecatch.py で作る
