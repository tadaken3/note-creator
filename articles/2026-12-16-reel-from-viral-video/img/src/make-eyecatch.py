from PIL import Image, ImageDraw, ImageFont, ImageFilter
import subprocess
FP='/tmp/claude-0/s/838852136636/scratchpad/fonts/NotoSansJP.ttf'
def font(size,w='Bold'):
    f=ImageFont.truetype(FP,size); f.set_variation_by_name(w); return f
W,H=1280,670; bg=(14,21,36)
green=(52,211,153); white=(245,247,250); gray=(150,160,178)
im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
for x in range(0,W,40): d.line([(x,0),(x,H)],fill=(20,29,48))
for y in range(0,H,40): d.line([(0,y),(W,y)],fill=(20,29,48))
X=64
d.text((X,70),"kuaさんのnoteで、動画の質は上がった。でも…",font=font(26,'Medium'),fill=gray)
d.text((X,130),"アプリのPR動画で",font=font(58,'Black'),fill=white)
d.text((X,205),"大切なのは",font=font(58,'Black'),fill=white)
d.text((X-14,285),"「何を届けたいか」",font=font(76,'Black'),fill=green)
d.text((X,385),"という熱量だった",font=font(58,'Black'),fill=white)
d.line([(X,520),(600,520)],fill=(40,52,76),width=2)
d.text((X,545),"Ken.T ｜ THE SAUNAをClaude Codeといっしょに開発中",font=font(20,'Medium'),fill=gray)
f="/root/.claude/uploads/520dcb64-1838-5531-ac51-338f0a30344d/55d60c6e-THE_SAUNA_Price_500yen_13s.mp4"
def frame(t,p):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t),'-i',f,'-frames:v','1',p],check=True); return Image.open(p).convert('RGB')
def phone(img,h):
    w=int(img.width*h/img.height); r=img.resize((w,h),Image.LANCZOS)
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle([0,0,w-1,h-1],radius=22,fill=255); return r,m,w
ph1,m1,w1=phone(frame(10.6,'/tmp/claude-0/s/838852136636/scratchpad/e1.jpg'),520)
ph2,m2,w2=phone(frame(12.6,'/tmp/claude-0/s/838852136636/scratchpad/e2.jpg'),440)
x1,y1=W-w1-70,75; x2,y2=x1-w2+60,150
im.paste(Image.blend(ph2,Image.new('RGB',ph2.size,bg),0.35),(x2,y2),m2)
glow=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(glow).rounded_rectangle([x1-8,y1-8,x1+w1+8,y1+528],radius=28,fill=(52,211,153,110))
im.paste(glow.filter(ImageFilter.GaussianBlur(18)),(0,0),glow.filter(ImageFilter.GaussianBlur(18)))
im.paste(ph1,(x1,y1),m1)
ImageDraw.Draw(im).rounded_rectangle([x1-2,y1-2,x1+w1+1,y1+521],radius=23,outline=green,width=3)
im.save('articles/2026-12-16-reel-from-viral-video/img/eyecatch.png')
