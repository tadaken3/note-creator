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
table('fig-tutorial.png','チュートリアルの白い枠のずれ',['','最初のやり方','変えたあと'],
      [['直し方','ずれを1つずつ直す','押せる所をしぼる'],
       ['確認','スクショ36枚','枠の外を150回ずつ押す'],
       ['章の数','13章','8章']],
      [220,440,508],hi=lambda r,i:i==2)

# 見出し画像（1280×670）。店の画面を暗くして、短い句を2行で載せる
W,H=1280,670
s=Image.open(D+'fig-store.png').convert('RGB')
sc=max(W/s.width,H/s.height); s=s.resize((int(s.width*sc)+1,int(s.height*sc)+1),Image.LANCZOS)
x0=(s.width-W)//2; y0=(s.height-H)//2; s=s.crop((x0,y0,x0+W,y0+H))
im=Image.blend(ImageEnhance.Brightness(s).enhance(0.55),Image.new('RGB',(W,H),bg),0.45)
d=ImageDraw.Draw(im)
def stroke(xy,t,f,fill):
    d.text(xy,t,font=f,fill=fill,stroke_width=6,stroke_fill=bg)
stroke((64,60),'THE SAUNAの開発メモから',font(34,'Bold'),white)
stroke((56,150),'ボタンを消したら',font(132,'Black'),acc)
stroke((56,330),'面白くなった',font(132,'Black'),white)
stroke((64,560),'Ken.T ｜ Claude Codeといっしょに開発中',font(30,'Bold'),white)
im.save(D+'eyecatch.png'); print('eyecatch',im.size)
im.resize((290,int(290*H/W)),Image.LANCZOS).save('/tmp/claude-0/s/735588363923/scratchpad/eyecatch-290.png')
