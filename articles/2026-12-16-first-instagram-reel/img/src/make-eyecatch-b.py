from PIL import Image, ImageDraw, ImageFont, ImageFilter
FP='/tmp/claude-0/s/838852136636/scratchpad/fonts/NotoSansJP.ttf'
D='articles/2026-12-16-first-instagram-reel/img/'
def font(size,w='Bold'):
    f=ImageFont.truetype(FP,size); f.set_variation_by_name(w); return f
W,H=1280,670; bg=(14,21,36)
acc=(255,213,74); white=(245,247,250); gray=(150,160,178)
im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
for x in range(0,W,40): d.line([(x,0),(x,H)],fill=(20,29,48))
for y in range(0,H,40): d.line([(0,y),(W,y)],fill=(20,29,48))
X=64
d.text((X,70),"Instagramに初めて出したリールの数字",font=font(26,'Medium'),fill=gray)
d.text((X,130),"初めてのリールは",font=font(58,'Black'),fill=white)
d.text((X,205),"1,475回見られて、",font=font(58,'Black'),fill=white)
d.text((X,280),"3秒で半分が",font=font(80,'Black'),fill=acc)
d.text((X,385),"離れていた",font=font(58,'Black'),fill=white)
d.line([(X,520),(600,520)],fill=(40,52,76),width=2)
d.text((X,545),"Ken.T ｜ THE SAUNAをClaude Codeといっしょに開発中",font=font(20,'Medium'),fill=gray)
def phone(p,h):
    img=Image.open(p).convert('RGB'); w=int(img.width*h/img.height); r=img.resize((w,h),Image.LANCZOS)
    m=Image.new('L',(w,h),0); ImageDraw.Draw(m).rounded_rectangle([0,0,w-1,h-1],radius=22,fill=255); return r,m,w
ph1,m1,w1=phone(D+'src/500yen-0.5.jpg',520)
ph2,m2,w2=phone(D+'src/water9-0.5.jpg',440)
x1,y1=W-w1-70,75; x2,y2=x1-w2+60,150
im.paste(Image.blend(ph2,Image.new('RGB',ph2.size,bg),0.15),(x2,y2),m2)
glow=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(glow).rounded_rectangle([x1-8,y1-8,x1+w1+8,y1+528],radius=28,fill=acc+(110,))
g=glow.filter(ImageFilter.GaussianBlur(18)); im.paste(g,(0,0),g)
im.paste(ph1,(x1,y1),m1)
d=ImageDraw.Draw(im)
d.rounded_rectangle([x1-2,y1-2,x1+w1+1,y1+521],radius=23,outline=acc,width=3)
# 3秒の時点のバッジ
bx,by,bw,bh=x1+20,y1+400,w1-40,96
d.rounded_rectangle([bx,by,bx+bw,by+bh],radius=16,fill=(14,21,36))
d.rounded_rectangle([bx,by,bx+bw,by+bh],radius=16,outline=acc,width=2)
t1="500円編 3秒で"; f1=font(20,'Bold'); d.text((bx+(bw-d.textlength(t1,font=f1))/2,by+10),t1,font=f1,fill=white)
t2="48%"; f2=font(48,'Black'); d.text((bx+(bw-d.textlength(t2,font=f2))/2,by+32),t2,font=f2,fill=acc)
bx2,by2,bw2,bh2=x2+16,y2+330,w2-110,90
d.rounded_rectangle([bx2,by2,bx2+bw2,by2+bh2],radius=14,fill=(14,21,36),outline=(120,200,255),width=2)
t3="9℃編 3秒で"; f3=font(18,'Bold'); d.text((bx2+(bw2-d.textlength(t3,font=f3))/2,by2+8),t3,font=f3,fill=white)
t4="35%"; f4=font(44,'Black'); d.text((bx2+(bw2-d.textlength(t4,font=f4))/2,by2+28),t4,font=f4,fill=(120,200,255))
im.save(D+'eyecatch-b.png')
