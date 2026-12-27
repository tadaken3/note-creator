# 紐を広げて撮り直したマスクの写真を切り抜く（描き足しはしない）。リポジトリの直下で
#   python3 articles/2026-12-28-sauna-mask/img/src/cutout-mask.py
import cv2, numpy as np
D='articles/2026-12-28-sauna-mask/img/'
im=cv2.imread(D+'fig-mask-strap.jpg'); h,w=im.shape[:2]
sm=cv2.GaussianBlur(im,(5,5),0).astype(int); B,G,R=sm[...,0],sm[...,1],sm[...,2]; g=(R+G+B)//3
fg=(g<100)&(R-B<np.where(g>40,14,24))
tag=np.zeros((h,w),np.uint8); cv2.fillPoly(tag,[np.array([(x*w/2000,y*h/1500) for x,y in [(1180,595),(1410,595),(1400,865),(1172,862)]],np.int32)],1)
a=np.where(fg|(tag==1),255,0).astype(np.uint8)
a=cv2.morphologyEx(a,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
n,l,st,_=cv2.connectedComponentsWithStats(a); a=np.where(l==1+st[1:,4].argmax(),255,0).astype(np.uint8)
n,l,st,_=cv2.connectedComponentsWithStats(255-a)
for i in range(1,n):
    if st[i,4]<h*w*.003 and g[l==i].mean()<90 and (R-B)[l==i].mean()<30: a[l==i]=255
a=cv2.GaussianBlur(cv2.erode(a,np.ones((3,3),np.uint8)),(5,5),0)
cv2.imwrite(D+'src/mask-strap-cutout.png',np.dstack([im,a]))
