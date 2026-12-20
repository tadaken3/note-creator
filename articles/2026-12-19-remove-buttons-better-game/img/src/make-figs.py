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
# 3つの案の表の下に、いまの仕入れの画面（ゲームの main 89e22f9 を shot.py で撮ったもの）を、印をつけて足す。
# サウナハットの1行から、品名・在庫・来月の数（左）と、毎月の発注のボタン（右）だけを切り出して並べる。
def goods_shot(fig,shot):
    from PIL import Image as I
    top=I.open(D+fig).convert('RGB'); src=I.open(D+'src/shots/'+shot).convert('RGB')
    K=2; Y0,Y1=194,258                                   # 画面（1024×576）でのサウナハットの行
    left=src.crop((80,Y0,500,Y1)); right=src.crop((836,Y0,1008,Y0+54))
    gap=20; strip=I.new('RGB',(left.width+gap+right.width,Y1-Y0),(44,36,30))
    strip.paste(left,(0,0)); strip.paste(right,(left.width+gap,(strip.height-right.height)//2))
    strip=strip.resize((strip.width*K,strip.height*K),I.NEAREST)
    W=top.width; pad=56; sx=(W-strip.width)//2
    c=I.new('RGB',(W,top.height+90+strip.height+70+2*64+20),bg); c.paste(top,(0,0)); d=ImageDraw.Draw(c)
    y=top.height
    d.text((pad,y+20),'いまの仕入れの画面（サウナハットの行）',font=font(40,'Black'),fill=white)
    y+=90; c.paste(strip,(sx,y))
    def circle(cx,cy,n,r=26):
        d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=acc); d.text((cx,cy),n,font=font(32,'Black'),fill=bg,anchor='mm')
    def box(x0,y0,x1,y1,n):   # 切り出した帯の中の座標（拡大前）
        bx0,by0,bx1,by1=sx+x0*K,y+y0*K,sx+x1*K,y+y1*K
        d.rounded_rectangle((bx0-6,by0-6,bx1+6,by1+6),radius=12,outline=acc,width=6); circle(bx0-2,by0-6,n)
    box(left.width+gap+2,(Y1-Y0-54)//2+2,left.width+gap+right.width-4,(Y1-Y0+54)//2-6,'1')   # 毎月の発注のボタン
    box(204,32,418,62,'2')                                             # 来月 480個
    y+=strip.height+50
    for n,text in (('1','毎月の発注。「需要の80%・需要どおり・需要120%」から選ぶ'),
                   ('2','在庫が残っていても、来月はこの数が届く')):
        circle(pad+26,y+26,n); d.text((pad+70,y+26),text,font=font(34,'Bold'),fill=white,anchor='lm'); y+=64
    c.save(D+fig); print(fig,c.size)
goods_shot('fig-restock.png','89e22f9-goods.png')
table('fig-tutorial.png','チュートリアルの白い枠のずれ',['','最初のやり方','変えたあと'],
      [['直し方','ずれを1つずつ直す','押せる所をしぼる'],
       ['確認','スクショ36枚','枠の外を150回ずつ押す'],
       ['章の数','13章','8章']],
      [220,440,508],hi=lambda r,i:i==2)
# 見出し画像は make-eyecatch.py で作る
