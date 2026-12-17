import cv2,numpy as np
from scipy.interpolate import PchipInterpolator as P
m=cv2.imread('shtory_ns3.png',-1); H,W=m.shape[:2]
hsv=cv2.cvtColor(m[...,:3],cv2.COLOR_BGR2HSV)
g=((hsv[...,0]>=12)&(hsv[...,0]<=32)&(hsv[...,1]>70)&(m[...,3]>128))
def edge(pts,x0,x1):
    xs,ys=zip(*pts); f=P(xs,ys); e=np.full(W,-1,np.float32)
    for x in range(max(x0,0),min(x1,W)):
        y0=f(x); col=np.where(g[max(int(y0-70),0):int(y0+70),x])[0]
        e[x]=(max(int(y0-70),0)+col.max()) if len(col) else y0
    k=np.where(e>=0)[0]; e[k]=cv2.GaussianBlur(e[k].reshape(1,-1),(0,0),4).ravel()
    return e
C=edge([(285,20),(330,90),(400,200),(500,310),(600,375),(700,395),(800,385),(900,340),(1000,250),(1080,140),(1140,40),(1165,0)],285,1165)
L=edge([(0,330),(100,380),(200,395),(300,360),(400,250),(440,200)],0,440)
R=edge([(990,210),(1030,250),(1100,330),(1250,395),(1350,380),(1437,330)],990,1438)
yy=np.arange(H)[:,None]
def mask(e): return ((e[None,:]>=0)&(yy<e[None,:]+4)).astype(np.float32)
mC=mask(C); mS=np.maximum(mask(L),mask(R))*(1-mC)
def sh(mk,dy,bl): 
    s=cv2.GaussianBlur(mk,(0,0),bl); return np.roll(s,dy,0)
k=float(__import__('os').environ.get('K','0.38'))
s=np.maximum(sh(mC,12,9)*(1-mC), sh(np.maximum(mC,mS),12,9)*(1-mC)*(1-mS))*k
rgb=m[...,:3].astype(np.float32); dark=np.float32([60,40,90])
rgb=rgb*(1-s[...,None])+dark*s[...,None]
o=m.copy(); o[...,:3]=np.clip(rgb,0,255).astype(np.uint8); cv2.imwrite('shtory_ns4.png',o)
bg=np.full((H,W,3),(110,70,30),np.uint8); al=o[...,3:4]/255.
cv2.imwrite('/tmp/claude-0/s/947371704263/scratchpad/sw.jpg',cv2.resize((o[...,:3]*al+bg*(1-al)).astype(np.uint8)[:700],None,fx=0.45,fy=0.45))
