# 17.42–21.1 «все иллюстрации» (Лила 18.12): розовый фон -> сетка всех 40 карт едет вверх,
# 18+ размыты; карты переворачиваются волной; приближение к одной рубашке; из неё веер рубашек вверх
ILL_T0=17.42; FLIP_T=(19.30,19.95); ZOOM_T=(19.95,20.40); FAN2_T=20.40
BLUR18={15,17,28,31,39}
GC,GGAP=5,14; GW=int((W-(GC+1)*GGAP)/GC); GH=int(GW*1118/800)
GROWS=7
NUMS=[n for n in range(1,41) if n not in BLUR18]   # Лила 18.12: карты 18+ не показывать вовсе — 35 карт, 7 рядов
ILL_C={}
def _ill_load():
    for n in range(1,41):
        im=_card(n,600)
        ILL_C[n]=im
    ILL_C['rub']=cv2.resize(RUB,(int(600*RUB.shape[1]/RUB.shape[0]),600),interpolation=cv2.INTER_AREA)
def _gpos(i):  # центр карты i (0..39) в координатах сетки
    r,c=divmod(i,GC); return GGAP+c*(GW+GGAP)+GW/2, GGAP+r*(GH+GGAP)+GH/2
def _scroll(t):  # сдвиг сетки по y
    u=(t-ILL_T0)/(ZOOM_T[0]-ILL_T0)
    return 20-150*(0.3*u+0.7*ease(u))   # едет вверх, низ сетки не выходит в кадр
def _put(cv,img,cx,cy,h,sx=1,op=1):
    w=int(img.shape[1]*h/img.shape[0]); ww=max(2,int(w*sx)); hh=int(h)
    if cx+ww/2<0 or cx-ww/2>W or cy+hh/2<0 or cy-hh/2>H: return
    c=cv2.resize(img,(ww,hh),interpolation=cv2.INTER_AREA); m=rmask(ww,hh,max(3,int(hh/30*sx)))
    paste(cv,c,m,int(cx-ww/2),int(cy-hh/2),op)
FOCUS=[None]
FH2=440; FPIV2=int(500*FH2/400); FTOP2=360
def ill_scene(cv,t):
    if not ILL_C: _ill_load()
    op=min(1,(t-ILL_T0)/0.25)
    if t<FAN2_T:
        # фон сетки
        bg=np.float32([246,222,232]); cv[:]=cv*(1-op)+bg*op
        sy=_scroll(min(t,ZOOM_T[0]))
        if FOCUS[0] is None:   # карта, которая к началу приближения ближе всех к центру веера
            ys=_scroll(ZOOM_T[0]); FOCUS[0]=min([i for i in range(35) if i%GC==2],key=lambda i:abs(_gpos(i)[1]+ys-(FTOP2+FH2/2)))
        fi=FOCUS[0]; fx,fy=_gpos(fi); fy+=sy
        z=eio((t-ZOOM_T[0])/(ZOOM_T[1]-ZOOM_T[0])); s=1+(FH2/GH-1)*z
        tx,ty=fx+(540-fx)*z, fy+(FTOP2+FH2/2-fy)*z
        for i in range(35):
            gx,gy=_gpos(i); gy+=sy; cx=tx+(gx-fx)*s; cy=ty+(gy-fy)*s
            r,c=divmod(i,GC)
            d=FLIP_T[0]+0.035*abs(c-2)+0.05*max(0,r-int(-sy//(GH+GGAP)))
            p=min(max((t-d)/0.28,0),1)
            if p<0.5: img,sx=ILL_C[NUMS[i]],max(0.02,math.cos(p*math.pi))
            else: img,sx=ILL_C['rub'],max(0.02,-math.cos(p*math.pi))
            o=op*(1 if i==fi else 1-z)
            _put(cv,img,cx,cy,GH*s,sx,o)
    else:
        bg=np.float32([246,222,232]); cv[:]=bg
        u=t-FAN2_T; e=eio(u/0.5)
        c,m=card_rgba(ILL_C['rub'],FH2)
        for i in sorted(range(9),key=lambda i:-abs(i-4)):
            k=i-4; rot_paste(cv,c,m,540,FTOP2+FH2/2,-k*5*e,FPIV2,1,shad=0.35)
