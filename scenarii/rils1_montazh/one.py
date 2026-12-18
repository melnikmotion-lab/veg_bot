# Лила 18.12: при каждом подарке — огромная цифра позади неё, вверху, как в ролике «Мой папа кришнаит»:
# плоская розовая (232,142,170), жирный круглый шрифт, точечная тень вправо-вниз. Маленькая «1» у подарка убирается.
ONE_T=(9.94,11.5)   # падает вместе с выходом подарка, уходит вместе с ним (Лила 18.12)
NUMPINK=np.float32([232,142,170]); DOTC=np.float32([214,96,140])
def _numlayer(s,cx,top,hgt):
    f=ImageFont.truetype(FONT,int(hgt*1.38)); f.set_variation_by_name('Black')
    L=Image.new('L',(W,H),0); d=ImageDraw.Draw(L); b=d.textbbox((0,0),s,font=f)
    d.text((cx-(b[0]+b[2])/2,top-b[1]),s,font=f,fill=255)
    a=cv2.GaussianBlur(np.asarray(L,np.float32)/255,(0,0),0.7)
    sh=np.roll(np.roll(a,26,0),30,1)
    dots=np.zeros((H,W),np.float32); S=18
    for y in range(0,H,S):
        for x in range((y//S%2)*S//2,W,S): cv2.circle(dots,(x,y),5,1.0,-1,cv2.LINE_AA)
    return a,np.clip(sh*dots-a,0,1)
NUMC={}
def _sh(x,d):
    r=np.zeros_like(x)
    if d>0: r[d:]=x[:-d]
    else: r[:d]=x[-d:]
    return r
NTOP,NHGT=170,760
_T=[0]
def one_draw(cv,t,where):
    if not (ONE_T[0]<=t<ONE_T[1]): return
    u=t-ONE_T[0]; v=ONE_T[1]-t
    op=min(1,u/0.08)*min(1,v/0.3)
    if '1' not in NUMC: NUMC['1']=_numlayer('1',540,NTOP,NHGT)
    a,dt=NUMC['1']
    # падает сверху с лёгким отскоком, уходит вниз
    p=min(1,u/0.45); dy=-(1-p)**2*700+(30*math.sin(p*math.pi)*(p>0.6))
    if v<0.3: dy+=(1-v/0.3)**2*900   # уходит вниз (Лила 18.12)
    dy=int(dy)
    if dy: a=_sh(a,dy); dt=_sh(dt,dy)
    cv[:]=cv*(1-dt[...,None]*op)+DOTC*dt[...,None]*op
    cv[:]=cv*(1-a[...,None]*op)+NUMPINK*a[...,None]*op
_room0=room
def room(fr,m,t):
    _T[0]=t
    if ONE_T[0]<=t<ONE_T[1]:
        f2=fr.copy(); one_draw(f2,t,'room'); paste(f2,fr,m,0,0); fr=f2
    return _room0(fr,m,t)
_numlabel0=numlabel
def numlabel(cv,k,x,base,sc,op):
    if k==0 and _T[0]>=ONE_T[0]: return     # не повторять «1» рядом с большой
    _numlabel0(cv,k,x,base,sc,op)
