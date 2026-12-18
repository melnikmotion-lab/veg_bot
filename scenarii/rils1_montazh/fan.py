# 16.6–18.3: как на обложке поста о картах (karuseli/post_karty/post_1): коробка по центру,
# по бокам карты 38 и 37, золотая наклейка «40 карт, нарисованных от руки»
PK='/tmp/claude-0/s/947371704263/scratchpad/pk/'
GS=0.82; GX0,GY0=540,345            # масштаб группы и куда встаёт верх коробки (слайд: x540, y395)
def _ly(k):
    r,a=load(PK+'L_%s.png'%k); h,w=a.shape
    r=cv2.resize(r,(int(w*GS),int(h*GS)),interpolation=cv2.INTER_AREA); a=cv2.resize(a,(int(w*GS),int(h*GS)),interpolation=cv2.INTER_AREA)
    return r,a
LY={k:_ly(k) for k in ['glow','cl','cr','box','st','sp']}
def _gp(k,dx=0,dy=0,op=1,cv=None,s=1):
    r,a=LY[k]; x=GX0-540*GS+dx; y=GY0-395*GS+dy
    if s!=1:   # масштаб вокруг центра своей непрозрачной части
        ys,xs=np.nonzero(a>0.05); cx,cy=xs.mean(),ys.mean()
        M=np.float32([[s,0,cx*(1-s)],[0,s,cy*(1-s)]]); r=cv2.warpAffine(r,M,(a.shape[1],a.shape[0])); a=cv2.warpAffine(a,M,(a.shape[1],a.shape[0]))
    paste(cv,r,a,x,y,op)
def fan_scene(cv,t):
    u=t-16.6
    _gp('glow',op=min(1,u/0.4),cv=cv)
    e=eio((u-0.2)/0.55)                     # карты выезжают из-за коробки в стороны
    _gp('cl',dx=22+(1-e)*230,dy=(1-e)*40,op=min(1,max(0,(u-0.2)/0.15)),cv=cv)
    _gp('cr',dx=-22-(1-e)*230,dy=(1-e)*40,op=min(1,max(0,(u-0.2)/0.15)),cv=cv)
    _gp('box',op=min(1,u/0.15),s=0.9+0.1*ease(u/0.3),cv=cv)
    v=(u-0.85)/0.3                          # наклейка «прыгает»
    if v>0: _gp('st',op=min(1,v*3),s=(1.15-0.15*ease(v)) if v<1 else 1,cv=cv)
    w=(u-0.5)
    if w>0: _gp('sp',op=min(1,w/0.3)*(0.75+0.25*math.sin(u*5)),cv=cv)
