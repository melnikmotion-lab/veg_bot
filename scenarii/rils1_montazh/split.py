# 16.6–21.1: она слева на розовом фоне приложения, справа вертится коробка «Тайный сад», потом открываются карты
exec(open('box3.py').read())
PBG=np.float32([250,237,242])
def _card(n,h=1300):
    im=cv2.imread('/home/user/she-bot/static/s/%02d.jpg'%n)[...,::-1].astype(np.float32); k=h/im.shape[0]
    return cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
RUB=cv2.imread('/home/user/she-bot/design/novyi_god/ishodniki/rubashka_tainyi_sad.png')[...,::-1].astype(np.float32)
RUB=cv2.resize(RUB,(int(1300*RUB.shape[1]/RUB.shape[0]),1300),interpolation=cv2.INTER_AREA)
SPL_CARDS=[(18.30,21),(19.40,4),(20.40,10)]
SC_={n:_card(n) for _,n in SPL_CARDS}
def rmask(w,h,r=18):
    im=Image.new('L',(w*2,h*2),0); ImageDraw.Draw(im).rounded_rectangle((0,0,w*2-1,h*2-1),r*2,fill=255)
    return np.asarray(im.resize((w,h),Image.LANCZOS),np.float32)/255
BX,BY=590,690
BOXH=760
CV=os.environ.get('CV','B')
CX_,CY_,CH={'A':(540,960,1230),'B':(540,640,820)}[CV]
SIDEX={'A':-40,'B':-40}[CV]           # центр коробки/карты справа
HS,HX,HY=0.85,85,540  # она: масштаб и место
def shadow_ell(cv,cx,cy,rx,op):
    g=np.exp(-(((xx-cx)/rx)**2+((yy-cy)/(rx*0.14))**2))*op; cv[:]=cv*(1-g[...,None])+np.float32([150,90,110])*g[...,None]
def flat_card(cv,img,sx,op=1):
    """карта шириной img*sx (sx 0..1), по центру BX,BY"""
    h=CH; w=int(img.shape[1]*CH/img.shape[0]); ww=max(2,int(w*sx)); c=cv2.resize(img,(ww,h),interpolation=cv2.INTER_AREA)
    m=rmask(ww,h,int(CH/30*sx)+2); x=int(CX_-ww/2); y=int(CY_-h/2)
    sh=cv2.GaussianBlur(np.pad(m,40),(0,0),16)*0.35*op
    paste(cv,np.zeros((h+80,ww+80,3),np.float32)+np.float32([120,50,80]),sh,x-40+6,y-40+16)
    paste(cv,c,m,x,y,op)
EDGE=np.clip((W-1-np.arange(W,dtype=np.float32))/110,0,1)[None,:]*np.ones((H,1),np.float32)
EDGE0=np.clip((W-1-np.arange(W,dtype=np.float32))/20,0,1)[None,:]*np.ones((H,1),np.float32)  # до 18.3 край за кадром айфона
exec(open('fan.py').read())
exec(open('ill.py').read())
def split(fr,m,t):
    m=cv2.resize(cv2.imread('mask2/%05d.png'%int(round(t*30)),0),(W,H),interpolation=cv2.INTER_LINEAR).astype(np.float32)/255
    cv=np.zeros((H,W,3),np.float32)+PBG
    g=np.clip((yy-300)/1600,0,1)[...,None]*0.06; cv=cv*(1-g)+np.float32([235,190,208])*g
    if 'one_draw' in globals(): one_draw(cv,t,'pink')
    # коробка или карта
    if t<17.42:
        fan_scene(cv,t)
    elif True:
        ill_scene(cv,t)
    else:
        i=max(j for j,(t0,_) in enumerate(SPL_CARDS) if t>=t0); t0,n=SPL_CARDS[i]; u=t-t0
        prev=SC_[SPL_CARDS[i-1][1]] if i>0 else None
        if i==0:
            e=ease(u/0.2)
            if u<0.15: pass
            if u<0.45: flat_card(cv,RUB,1,min(1,u/0.12))
            else:
                p=(u-0.45)/0.3
                if p<0.5: flat_card(cv,RUB,max(0.02,math.cos(p*math.pi)))
                elif p<1: flat_card(cv,SC_[n],max(0.02,-math.cos(p*math.pi)))
                else: flat_card(cv,SC_[n],1)
        else:
            p=u/0.5
            if p<0.25: flat_card(cv,prev,max(0.02,math.cos(p*2*math.pi)))
            elif p<0.5: flat_card(cv,RUB,max(0.02,-math.cos(p*2*math.pi)))
            elif p<0.75: flat_card(cv,RUB,max(0.02,math.cos((p-0.5)*2*math.pi)))
            elif p<1: flat_card(cv,SC_[n],max(0.02,-math.cos((p-0.5)*2*math.pi)))
            else: flat_card(cv,SC_[n],1)
    # она
    hs,hx,hy=(HS,HX,HY)   # Лила 18.12: она на одном месте, карта по центру над ней
    rgb=cv2.resize(fr,None,fx=hs,fy=hs,interpolation=cv2.INTER_AREA); a=cv2.resize(m*(EDGE if t<15.38 else EDGE0),None,fx=hs,fy=hs,interpolation=cv2.INTER_AREA)
    sh=cv2.GaussianBlur(a,(0,0),18)*0.25; paste(cv,np.zeros_like(rgb)+np.float32([120,50,80]),sh,hx+10,hy+10)
    paste(cv,rgb,a,hx,hy)
    return cv
exec(open('one.py').read())
