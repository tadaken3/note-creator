# 本文の表を画像にする（noteのエディタには表の機能がないため）
from PIL import Image, ImageDraw, ImageFont
FP='/tmp/claude-0/s/838852136636/scratchpad/fonts/NotoSansJP.ttf'
D='articles/2026-12-16-first-instagram-reel/img/'
def font(size,w='Bold'):
    f=ImageFont.truetype(FP,size); f.set_variation_by_name(w); return f
bg=(14,21,36); line=(44,58,84); white=(245,247,250); gray=(150,160,178)
acc=(255,213,74); blue=(120,200,255)
def table(path,title,cols,rows,widths,colors=None,note=None):
    W=1280; pad=56; rh=92; th=72; top=130 if title else 50
    notes=([note] if isinstance(note,str) else note) if note else []
    H=top+th+rh*len(rows)+(40+48*len(notes) if notes else 50)
    im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
    if title: d.text((pad,48),title,font=font(36,'Black'),fill=white)
    xs=[pad]; 
    for w in widths: xs.append(xs[-1]+w)
    y=top
    for i,c in enumerate(cols):
        f=font(26,'Bold'); fill=(colors[i] if colors and colors[i] else gray)
        d.text((xs[i]+20,y+th/2),c,font=f,fill=fill,anchor='lm')
    y+=th; d.line([(pad,y),(xs[-1],y)],fill=gray,width=2)
    for r in rows:
        for i,c in enumerate(r):
            big=i>0 and colors and colors[i]
            f=font(40 if big else 32,'Black' if big else 'Bold')
            fill=colors[i] if big else white
            d.text((xs[i]+20,y+rh/2),c,font=f,fill=fill,anchor='lm')
        y+=rh; d.line([(pad,y),(xs[-1],y)],fill=line,width=2)
    for k,n in enumerate(notes): d.text((pad,y+26+48*k),n,font=font(30,'Medium'),fill=gray)
    im.save(D+path,quality=92); print(path,im.size)
table('fig-plan.png','冒頭の形を4本で交互に試す',['日','動画','冒頭'],
      [['12/16','入館料','説から'],['12/17','水風呂','結果から'],['12/18','110℃','説から'],['12/21','黒字に戻る？','結果から']],
      [260,520,388],note='3秒の時点で何%残っているかを見る。目標は55%')
table('fig-result.png','3本の最初の数字',['','500円編','9℃編','110℃編'],
      [['閲覧','1,159回','145回','1,620回'],['平均の視聴時間','7秒','4秒','8秒'],['3秒の時点','48%','35%ほど','57.5%']],
      [330,280,280,278],colors=[None,acc,blue,(52,211,153)],note=['測った時点：500円編は公開2時間ほど、9℃編は1日半ほど、','110℃編は2時間45分ほど（Instagramのインサイトから）'])
