# 見出し画像（1280×670）。店の画面を暗くして、タイトルを3行で載せる
# リポジトリの直下で python3 articles/2026-12-19-remove-buttons-better-game/img/src/make-eyecatch.py
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
FP='/tmp/claude-0/s/735588363923/scratchpad/fonts/NotoSansJP.ttf'  # Noto Sans JP（可変フォント）
D='articles/2026-12-19-remove-buttons-better-game/img/'
def font(size,w='Bold'):
    f=ImageFont.truetype(FP,size); f.set_variation_by_name(w); return f
bg=(14,21,36); white=(245,247,250); acc=(255,213,74)
W,H=1280,670
s=Image.open(D+'src/store-bg.png').convert('RGB')  # 12/12 の記事の店の画面
sc=max(W/s.width,H/s.height); s=s.resize((int(s.width*sc)+1,int(s.height*sc)+1),Image.NEAREST)
x0=(s.width-W)//2; y0=(s.height-H)//2; s=s.crop((x0,y0,x0+W,y0+H))
im=Image.blend(ImageEnhance.Brightness(s).enhance(0.6),Image.new('RGB',(W,H),bg),0.4)
d=ImageDraw.Draw(im)
def t(xy,text,f,fill): d.text(xy,text,font=f,fill=fill,stroke_width=6,stroke_fill=bg)
t((64,60),'ゲームが面白くならないとき',font(44,'Bold'),white)
t((56,150),'足すのをやめて',font(128,'Black'),white)
t((56,320),'機能を減らした',font(128,'Black'),acc)
t((64,560),'Ken.T ｜ THE SAUNA開発者',font(30,'Bold'),white)
im.save(D+'eyecatch.png'); print(im.size)
