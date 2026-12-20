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
# 3つの案の表の下に、いまのグッズの画面（ゲームの main 89e22f9 の説明書用の画面）を足す
def append_shot(fig,shot,tag,label,crop):
    from PIL import Image as I
    top=I.open(D+fig).convert('RGB'); sh=I.open(D+'src/shots/'+shot).convert('RGB').crop(crop)
    W=top.width; pad=56; H=top.height+66+sh.height+40
    c=I.new('RGB',(W,H),bg); c.paste(top,(0,0)); d=ImageDraw.Draw(c); y=top.height
    tw=d.textlength(tag,font=font(30,'Black'))
    d.rounded_rectangle((pad,y,pad+tw+32,y+50),radius=10,fill=acc)
    d.text((pad+16,y+25),tag,font=font(30,'Black'),fill=bg,anchor='lm')
    d.text((pad+tw+52,y+25),label,font=font(30,'Bold'),fill=white,anchor='lm')
    c.paste(sh,((W-sh.width)//2,y+66)); c.save(D+fig); print(fig,c.size)
append_shot('fig-restock.png','89e22f9-manage_goods.png','いま','毎月届く。来月の数は、買いたい人の数（需要）に合わせる',(0,60,1024,505))
table('fig-tutorial.png','チュートリアルの白い枠のずれ',['','最初のやり方','変えたあと'],
      [['直し方','ずれを1つずつ直す','押せる所をしぼる'],
       ['確認','スクショ36枚','枠の外を150回ずつ押す'],
       ['章の数','13章','8章']],
      [220,440,508],hi=lambda r,i:i==2)
# 見出し画像は make-eyecatch.py で作る
