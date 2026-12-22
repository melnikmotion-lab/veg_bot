import numpy as np, cv2
from PIL import Image, ImageDraw
a=np.asarray(Image.open('N/%05d.jpg'%(round((13.9-6.9)*60)+1)).convert('RGB')).astype(int)
R,G,B=a[...,0],a[...,1],a[...,2]
bg=np.array([246,233,240]);dd=np.abs(a-bg).sum(2)
m=((dd>40)&~((B>=R-5)&(R>140))).astype(np.uint8)
yy,xx=np.mgrid[:a.shape[0],:a.shape[1]]; m[xx<309-(yy-566)*41/306]=0; m[:500]=0; m[915:]=0
m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8))
m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((7,7),np.uint8))
n,lab,st,_=cv2.connectedComponentsWithStats(m)
k=1+np.argmax(st[1:,4]); m=(lab==k).astype(np.uint8)
cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
m=np.zeros_like(m); cv2.drawContours(m,cs,-1,1,-1)
m=cv2.GaussianBlur(m.astype(float),(0,0),2.5)>0.5
m=cv2.dilate(m.astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
c=max(cs,key=len)[:,0]
c=cv2.approxPolyDP(c,1.0,True)[:,0]
np.save('box_cont.npy',c); print(len(c))
im=Image.fromarray(a.astype(np.uint8)); d=ImageDraw.Draw(im)
d.line([tuple(p) for p in c]+[tuple(c[0])],fill=(229,30,40),width=5,joint='curve')
im.crop((240,480,592,960)).resize((528,720)).save('hullchk.png')
