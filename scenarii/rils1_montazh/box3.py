# объёмная коробка «Тайный сад» из граней приложения (static/ny/box3), любой угол
import numpy as np,cv2,math
_B='/home/user/she-bot/static/ny/box3/sad_'
def _tx(f):
    im=cv2.imread(_B+f+'.webp',cv2.IMREAD_COLOR); return np.ascontiguousarray(im[...,::-1]).astype(np.float32)
BTX={f:_tx(f) for f in ('front','back','side','top','bottom')}
BW,BH,BT=73.0,101.2,22.0
def _faces():
    w,h,t=BW/2,BH/2,BT/2
    return [('front',[(-w,-h,t),(w,-h,t),(-w,h,t),(w,h,t)],1.0),
            ('back',[(w,-h,-t),(-w,-h,-t),(w,h,-t),(-w,h,-t)],1.0),
            ('side',[(w,-h,t),(w,-h,-t),(w,h,t),(w,h,-t)],0.9),
            ('side',[(-w,-h,-t),(-w,-h,t),(-w,h,-t),(-w,h,t)],0.9),
            ('top',[(-w,-h,-t),(w,-h,-t),(-w,-h,t),(w,-h,t)],1.04),
            ('bottom',[(-w,h,t),(w,h,t),(-w,h,-t),(w,h,-t)],0.85)]
FACES=_faces()
def box_rgba(ry,rx,hpx,ss=2):
    """ry — поворот вокруг вертикали, rx — наклон (плюс — видно верх); hpx — высота коробки в пикселях"""
    k=hpx/BH*ss; S=int(hpx*1.5*ss); c=S/2; d=BH*6
    a,b=math.radians(ry),math.radians(rx)
    def pr(p):
        x,y,z=p; x,z=x*math.cos(a)+z*math.sin(a),-x*math.sin(a)+z*math.cos(a)
        y,z=y*math.cos(b)-z*math.sin(b),y*math.sin(b)+z*math.cos(b)
        f=d/(d-z); return (c+x*f*k,c+y*f*k),z
    rgb=np.zeros((S,S,3),np.float32); al=np.zeros((S,S),np.float32)
    for name,P,sh in FACES:
        q=[pr(p) for p in P]; pts=np.float32([u for u,_ in q])
        v1=pts[1]-pts[0]; v2=pts[2]-pts[0]
        if v1[0]*v2[1]-v1[1]*v2[0]<=0: continue   # грань смотрит от нас
        T=BTX[name]; th,tw=T.shape[:2]
        M=cv2.getPerspectiveTransform(np.float32([(0,0),(tw,0),(0,th),(tw,th)]),pts[[0,1,2,3]])
        im=cv2.warpPerspective(T*sh,M,(S,S),flags=cv2.INTER_LINEAR)
        m=cv2.warpPerspective(np.ones((th,tw),np.float32),M,(S,S),flags=cv2.INTER_LINEAR)
        rgb=rgb*(1-m[...,None])+im*m[...,None]; al=np.maximum(al,m)
    if ss>1:
        rgb=cv2.resize(rgb,(S//ss,S//ss),interpolation=cv2.INTER_AREA); al=cv2.resize(al,(S//ss,S//ss),interpolation=cv2.INTER_AREA)
    return rgb,al
