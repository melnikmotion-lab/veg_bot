# 18.12 Лила: в шапке профиля пара стикеров-стрелочек указывает на ссылку
import numpy as np, cv2, math
def bez(p0,p1,p2,n=60):
    t=np.linspace(0,1,n)[:,None]; return (1-t)**2*np.float32(p0)+2*(1-t)*t*np.float32(p1)+t**2*np.float32(p2)
def arrow_layer(p0,c,p1,shape):
    h,w=shape; S=2
    pts=bez(p0,c,p1)*S; d=pts[-1]-pts[-6]; d/=np.linalg.norm(d); nx=np.float32([-d[1],d[0]])
    tip=pts[-1]+d*6*S; L=46*S
    head=np.int32([tip, tip-d*L+nx*L*0.62, tip-d*L-nx*L*0.62])
    body=np.int32(pts[:-4])
    def draw(th,hd):
        m=np.zeros((h*S,w*S),np.uint8)
        cv2.polylines(m,[body],False,255,th*S,cv2.LINE_AA)
        hh=head.astype(np.float32); cen=hh.mean(0); hh=np.int32(cen+(hh-cen)*hd)
        cv2.fillPoly(m,[hh],255,cv2.LINE_AA); cv2.polylines(m,[hh],True,255,int(th*S*0.6),cv2.LINE_AA)
        return cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    inner=draw(16,1.0); outer=draw(34,1.35)
    sh=cv2.GaussianBlur(np.roll(np.roll(outer,6,0),3,1),(0,0),6)*0.35
    return inner,outer,sh
ARR=[((1010,975),(930,770),(585,826)),   # справа, дугой к концу ссылки
     ((470,1105),(500,960),(400,880))]  # снизу, правее «lilarisyet», вверх к ссылке
_L={}
def apply(img,u,t0=(0.35,0.55)):
    for (a,c,b),s in zip(ARR,t0):
        if u<s: continue
        key=(a,b)
        if key not in _L: _L[key]=arrow_layer(a,c,b,img.shape[:2])
        inner,outer,sh=_L[key]
        p=min(1,(u-s)/0.25); q=1-(1-p)**3; sc=0.6+0.4*q+0.08*math.sin(min(1,p)*math.pi); al=min(1,p*3)
        cx,cy=(np.float32(a)+np.float32(b))/2
        M=np.float32([[sc,0,cx-cx*sc],[0,sc,cy-cy*sc]])
        wf=lambda x: cv2.warpAffine(x,M,(img.shape[1],img.shape[0]))*al
        si,so,ss=wf(inner),wf(outer),wf(sh)
        img[:]=img*(1-ss[...,None])
        img[:]=img*(1-so[...,None])+255*so[...,None]
        img[:]=img*(1-si[...,None])+np.float32([214,60,120])*si[...,None]
    return img
