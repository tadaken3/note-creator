# マスクとメッシュ君を写真から切り抜く。リポジトリの直下で
#   python3 articles/2026-12-28-sauna-mask/img/src/cutout.py
import cv2, numpy as np
D='articles/2026-12-28-sauna-mask/img/'
im=cv2.imread(D+'fig-mask.jpg'); h,w=im.shape[:2]
sm=cv2.GaussianBlur(im,(7,7),0).astype(int); B,G,R=sm[...,0],sm[...,1],sm[...,2]
g=(R+G+B)//3; yy,xx=np.mgrid[0:h,0:w]
def poly(pts):
    p=np.zeros((h,w),np.uint8); cv2.fillPoly(p,[np.array([(x*w/2000,y*h/1500) for x,y in pts],np.int32)],1); return p
# 台は赤みのある木、布は黒か紺。色で分ける
dark=(g<95)&(R-B<np.where(g>45,8,14))
# ひもとメッシュ君の間は影が濃いので、きびしく分ける
near=(xx>600*w/2000)&(xx<830*w/2000)&(yy>720*h/1500)&(yy<1260*h/1500)
dark&=~(near&(R-B>3)&(g>16))
# メッシュ君の頭は木の色と近いので、輪郭を手で決めてから色で整える
head=poly([(88,868),(92,800),(112,725),(140,650),(185,590),(245,535),(320,495),(375,476),(440,476),(505,490),(570,535),(625,595),(665,650),(700,710),(728,790),(744,880),(735,918),(700,925),(640,908),(580,882),(480,880),(380,886),(270,890),(180,885),(110,880)])
m=np.where(dark,cv2.GC_PR_FGD,cv2.GC_BGD).astype(np.uint8)
hd=cv2.dilate(head,np.ones((25,25),np.uint8)); he=cv2.erode(head,np.ones((25,25),np.uint8))
m[(hd==1)&~dark]=cv2.GC_PR_BGD; m[(head==1)]=cv2.GC_PR_FGD; m[he==1]=cv2.GC_FGD
x0,y0,x1,y1=20,400,790,960
sub=m[y0:y1,x0:x1].copy()
cv2.grabCut(im[y0:y1,x0:x1],sub,None,np.zeros((1,65)),np.zeros((1,65)),5,cv2.GC_INIT_WITH_MASK)
hs=np.zeros((h,w),bool); hs[y0:y1,x0:x1]=(sub==1)|(sub==3); hs&=cv2.dilate(head,np.ones((9,9),np.uint8))==1
tag=poly([(1366,640),(1545,618),(1612,870),(1420,892)])==1
a=np.where(dark|hs|tag,255,0).astype(np.uint8)
a=cv2.morphologyEx(a,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7)))
n,l,st,_=cv2.connectedComponentsWithStats(a)
a=np.where(np.isin(l,[i for i in range(1,n) if st[i,4]>h*w*.01]),255,0).astype(np.uint8)
n,l,st,_=cv2.connectedComponentsWithStats(255-a)
for i in range(1,n):
    if st[i,4]<h*w*.002 and g[l==i].mean()<100 and not (near[l==i].any() and (R-B)[l==i].mean()>3): a[l==i]=255
a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3),np.uint8)),(5,5),0)
cv2.imwrite(D+'src/mask-cutout.png',np.dstack([im,a]))
