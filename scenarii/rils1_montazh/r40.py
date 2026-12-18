# Рилс 1, 0–40,4 с целиком (Лила 18.12: «Монтируй все 40 сек»)
import os,sys,json
os.environ['KADRY']='0'; os.environ['DUR']='40.4'
exec(open('otr2.py').read().split('DUR=10')[0])
CHL=list(CH)
exec(open('st3.py').read())
exec(open('split.py').read())
BOX=(BOX[0],BOX[1]*0)   # Лила 18.12: при первом «метафорические женские карты» колоду не показывать — подарок вздрагивает, вспышка, искорки
_fan0=fan_scene
def fan_scene(cv,t): _fan0(cv,min(16.6+max(0.0,t-15.38),17.40))   # Лила 18.12: колода (веер как в сторис 4) — сразу на «метафорические»
_C13=[]
def fan_scene(cv,t,_f=fan_scene):
    _f(cv,t); u=t-16.25
    if u<=0: return
    if not _C13: _C13.append(_card(13,900))
    e=eio(u/0.9); h=int(FH+(CH*1.08-FH)*e); img=_C13[0]; w=int(img.shape[1]*h/img.shape[0])
    c=cv2.resize(img,(w,h),interpolation=cv2.INTER_AREA); m=rmask(w,h,max(4,h//30))
    cy=FTOP+FH/2+(CY_-FTOP-FH/2)*e; x=int(540-w/2); y=int(cy-h/2)
    sh=cv2.GaussianBlur(np.pad(m,40),(0,0),16)*0.35*e
    paste(cv,np.zeros((h+80,w+80,3),np.float32)+np.float32([120,50,80]),sh,x-40+6,y-40+16)
    paste(cv,c,m,x,y)   # Лила 18.12: главная карта веера (с мечом) увеличивается
def ill_scene(cv,t,_f=ill_scene):
    _f(cv,t); u=t-ILL_T0
    if u>=0.6: return
    e=eio(u/0.6); hb=CH*1.08; h=int(hb+(GH-hb)*e); img=_C13[0] if _C13 else _card(13,900); w=int(img.shape[1]*h/img.shape[0])
    gx,gy=_gpos(12); gy+=_scroll(t); cy=CY_+(gy-CY_)*e; x=int(gx-w/2); y=int(cy-h/2)
    c=cv2.resize(img,(w,h),interpolation=cv2.INTER_AREA); m=rmask(w,h,max(3,h//30))
    sh=cv2.GaussianBlur(np.pad(m,40),(0,0),16)*0.35*(1-e)
    paste(cv,np.zeros((h+80,w+80,3),np.float32)+np.float32([120,50,80]),sh,x-40+6,y-40+16)
    paste(cv,c,m,x,y)   # Лила 18.12: большая карта становится одной из всех — встаёт на своё место в сетке
END=float(os.environ.get('END','40.4'))
# субтитры: + «вариант второй»
if CHL[-1][0]<39: CHL.append((39.14,'вариант второй'))
CHE=[]
for i,(a,s) in enumerate(CHL):
    nb=CHL[i+1][0] if i+1<len(CHL) else END
    CHE.append((a,min(nb,endof(a,nb)+0.5),s))
# ---- 22.5–25.94: карты по центру над ней переворачиваются (21 → 4 → 10) ----
PC=[(22.50,21),(23.70,4),(24.90,10)]
for _,n in PC:
    if n not in SC_: SC_[n]=_card(n)
def pinkbg():
    cv=np.zeros((H,W,3),np.float32)+PBG
    g=np.clip((yy-300)/1600,0,1)[...,None]*0.06; return cv*(1-g)+np.float32([235,190,208])*g
def her(cv,fr,t,shadow=True):
    m=cv2.resize(cv2.imread('mask2/%05d.png'%int(round(t*30)),0),(W,H),interpolation=cv2.INTER_LINEAR).astype(np.float32)/255
    rgb=cv2.resize(fr,None,fx=HS,fy=HS,interpolation=cv2.INTER_AREA); a=cv2.resize(m*EDGE0,None,fx=HS,fy=HS,interpolation=cv2.INTER_AREA)
    sh=cv2.GaussianBlur(a,(0,0),18)*0.25; paste(cv,np.zeros_like(rgb)+np.float32([120,50,80]),sh,HX+10,HY+10)
    paste(cv,rgb,a,HX,HY)
def cards(fr,t):
    cv=pinkbg()
    i=max(j for j,(t0,_) in enumerate(PC) if t>=t0); t0,n=PC[i]; u=t-t0
    if i==0:
        if u<0.45: flat_card(cv,RUB,1,min(1,u/0.12))
        else:
            p=(u-0.45)/0.3
            if p<0.5: flat_card(cv,RUB,max(0.02,math.cos(p*math.pi)))
            elif p<1: flat_card(cv,SC_[n],max(0.02,-math.cos(p*math.pi)))
            else: flat_card(cv,SC_[n],1)
    else:
        prev=SC_[PC[i-1][1]]; p=u/0.5
        if p<0.25: flat_card(cv,prev,max(0.02,math.cos(p*2*math.pi)))
        elif p<0.5: flat_card(cv,RUB,max(0.02,-math.cos(p*2*math.pi)))
        elif p<0.75: flat_card(cv,RUB,max(0.02,math.cos((p-0.5)*2*math.pi)))
        elif p<1: flat_card(cv,SC_[n],max(0.02,-math.cos((p-0.5)*2*math.pi)))
        else: flat_card(cv,SC_[n],1)
    her(cv,fr,t); return cv
# ---- 25.94–39.14: запись экрана приложения во весь экран за ней ----
APP='/tmp/claude-0/s/947371704263/scratchpad/app/'
def _rec(d,mk):
    L=json.load(open(APP+d+'/log.json')); M=json.load(open(APP+mk)); return L,M[0][1]
RA=_rec('fra','marks.json'); RB=_rec('frb','marksc.json')
_IC={}
def appfr(rec,tau):
    L,t0=rec; c=[x for x in L if x[1]-t0<=tau]; fn=(c[-1] if c else L[0])[0]
    k=rec[0] is RA[0] and 'a' or 'b'; p=APP+('fra/' if k=='a' else 'frb/')+fn.split('/')[1]
    if p not in _IC:
        if len(_IC)>40: _IC.clear()
        _IC[p]=cv2.imread(p)[...,::-1].astype(np.float32)
    return _IC[p]
# (рилс t0, t1, запись, τ0, τ1, масштаб, точка записи (ax,ay) -> кадр (540,fy))
AS=[(25.94,28.38,RB,6.0,10.6, 0.65,1085,610,'cropbox'),
    (28.38,29.98,RA,15.0,18.4, 0.95,1000,600,None),
    (29.98,30.72,RA,18.9,20.3, 0.60,1300,600,None),
    (30.72,31.60,RA,39.3,41.6, 0.95,1000,600,'crop'),
    (31.60,32.68,RA,42.2,44.3, 0.60,1380,600,None),
    (32.68,34.82,RA,71.7,74.4, 0.95,450,620,None),
    (34.82,36.96,RB,0.8,2.94, 0.95,480,600,None),
    (36.96,39.14,RB,13.9,15.1, 0.65,1085,610,(37.62,38.12,0.80,2120,800))]
def appbg(img,s,ax,ay,fy):
    M=np.float32([[s,0,540-ax*s],[0,s,fy-ay*s]])
    c=img[8,8].copy()
    return cv2.warpAffine(img,M,(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
def app_scene(fr,t):
    for a,b,rec,t0_,t1_,sc,ay,fy,ex in AS:
        if a<=t<b: break
    tau=t0_+(t-a)*(t1_-t0_)/(b-a)
    img=appfr(rec,tau)
    if ex=='crop':   # Лила: карты 18+ не показывать — нижний ряд сетки за краем
        img=img.copy(); img[1960:]=img[1950:1951,5:6]
    elif ex=='cropbox':
        img=img.copy(); img[1800:]=img[1790:1791]
    elif ex:
        e=ease((t-ex[0])/(ex[1]-ex[0])); sc=sc+(ex[2]-sc)*e; ay=ay+(ex[3]-ay)*e; fy=fy+(ex[4]-fy)*e
    cv=appbg(img,sc,585,ay,fy)
    her(cv,fr,t); return cv
# ---- 39.14: «Вариант второй» — второй подарок над головой, огромная «2» позади неё ----
TWO_T=39.14
def two_draw(cv,t):
    u=t-TWO_T
    if u<0: return
    if '2' not in NUMC: NUMC['2']=_numlayer('2',540,NTOP,NHGT)
    a,dt=NUMC['2']; op=min(1,u/0.08)
    p=min(1,u/0.45); dy=int(-(1-p)**2*700+(30*math.sin(p*math.pi)*(p>0.6)))
    if dy: a=_sh(a,dy); dt=_sh(dt,dy)
    cv[:]=cv*(1-dt[...,None]*op)+DOTC*dt[...,None]*op
    cv[:]=cv*(1-a[...,None]*op)+NUMPINK*a[...,None]*op
def m2(t):
    return cv2.resize(cv2.imread('mask2/%05d.png'%int(round(t*30)),0),(W,H),interpolation=cv2.INTER_LINEAR).astype(np.float32)/255
def gift2(fr,m,t):
    u=t-TWO_T; f2=fr.copy(); two_draw(f2,t); paste(f2,fr,m,0,0); cv=f2
    sc=ease(u/0.2)*(1+0.15*math.sin(min(u/0.35,1)*math.pi))*GS*1.12
    gift(cv,1,W/2,GOB+4*math.sin(t*2.5+2),sc,2*math.sin(t*3+1),1)
    return cv
# ---- 28.38–34.82: расклады — Лила меньше, слева, лицо выше строки с именем; приложение левее кнопок (одобрено 18.12) ----
SP0,SP1,SPD=28.38,34.82,0.3
NEW={28.38:(0.55,1220,770),29.98:(0.46,1330,700),30.72:(0.55,1150,700),31.60:(0.46,1380,700),32.68:(0.62,560,560)}
FX=480
AS=[(a,b,r,t0,t1,*NEW[a],ex) if a in NEW else (a,b,r,t0,t1,s,ay,fy,ex) for a,b,r,t0,t1,s,ay,fy,ex in AS]
_ab0=appbg
def appbg(img,s,ax,ay,fy,_t=[0]):
    return _ab0(img,s,ax+((540-FX)/s if SP0<=_t[0]<SP1 else 0),ay,fy)
_her0=her
def her(cv,fr,t,shadow=True):
    appbg.__defaults__[0][0]=t
    if t<SP0 or t>=SP1+SPD: return _her0(cv,fr,t,shadow)
    e=ease((t-SP0)/SPD) if t<SP1 else 1-ease((t-SP1)/SPD)
    hs=HS+(0.5-HS)*e; hx=int(HX+(125-HX)*e); hy=int(HY+(int(1340-0.5*900)-HY)*e)
    m=cv2.resize(cv2.imread('mask2/%05d.png'%int(round(t*30)),0),(W,H),interpolation=cv2.INTER_LINEAR).astype(np.float32)/255
    rgb=cv2.resize(fr,None,fx=hs,fy=hs,interpolation=cv2.INTER_AREA); a=cv2.resize(m*EDGE0,None,fx=hs,fy=hs,interpolation=cv2.INTER_AREA)
    xx_=np.arange(a.shape[1]); a=a*(1-e+e*np.clip(np.minimum(a.shape[1]-1-xx_,xx_)/70,0,1))[None,:]
    sh=cv2.GaussianBlur(a,(0,0),18)*0.25; paste(cv,np.zeros_like(rgb)+np.float32([120,50,80]),sh,hx+10,hy+10); paste(cv,rgb,a,hx,hy)
def render(fr,fi,t):
    if t<15.16:   # Лила 18.12: убран лишний кадр (старый подарок 15.17–15.38)
        cv=room(fr,mask(fi),t); put_sv(cv,t); put_st3(cv,t)
        if 4.86<=t<5.95:
            q1=min(1,(t-4.86)/0.25); q2=min(1,max(0,(t-5.20)/0.22))
            ov=np.zeros((H,W),np.float32); x0,y0_,x1,y1_=610,195,875,495
            cv2.line(ov,(x0,y0_),(int(x0+(x1-x0)*q1),int(y0_+(y1_-y0_)*q1)),1.0,18,cv2.LINE_AA)
            if q2>0: cv2.line(ov,(x1,y0_),(int(x1+(x0-x1)*q2),int(y0_+(y1_-y0_)*q2)),1.0,18,cv2.LINE_AA)
            ov=cv2.GaussianBlur(ov,(0,0),1.2); cv[:]=cv*(1-ov[...,None])+np.float32([220,30,50])*ov[...,None]
        l=cur_t(t)
        if l: neon(cv,l)
    elif t<21.14: cv=split(fr,None,t)
    elif t<22.50: cv=room(fr,mask(fi),t)
    elif t<25.94: cv=cards(fr,t)
    elif t<39.14: cv=app_scene(fr,t)
    else: cv=gift2(fr,m2(t),t)
    s_=cur_sub(t)
    if s_ and t>=2.94: subtitle(cv,s_,SUBR)
    return cv

if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]!='video':
    TS=[float(x) for x in sys.argv[1].split(',')]; out=[]
    for t in TS:
        fi=int(round(t*FPS))
        raw=subprocess.run(['ffmpeg','-v','error','-ss',str(fi/FPS),'-i','r1.mov','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
        fr=np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(np.float32)
        out.append(Image.fromarray(np.clip(render(fr,fi,t),0,255).astype(np.uint8)[:,97:983]))
    for i,im in enumerate(out): im.save('r40_k%d.jpg'%(i+1),quality=90)
    c=Image.new('RGB',(232*len(out),500),'white'); d=ImageDraw.Draw(c)
    for i,im in enumerate(out): c.paste(im.resize((222,480)),(i*232,20)); d.text((i*232+4,2),'%d) %.1f с'%(i+1,TS[i]),fill=(0,0,0))
    c.save('r40_kadry.jpg',quality=85); print('ok')

if __name__=='__main__' and len(sys.argv)>1 and sys.argv[1]=='video':
    N=int(END*FPS); OUT='rils1_0-40.mp4'
    vid=subprocess.Popen(['ffmpeg','-v','error','-i','r1.mov','-frames:v',str(N),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    enc=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
       '-vf','crop=886:1920:97:0','-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','v_'+OUT],stdin=subprocess.PIPE)
    for fi in range(N):
        raw=vid.stdout.read(W*H*3)
        if len(raw)<W*H*3: break
        fr=np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(np.float32)
        enc.stdin.write(np.clip(render(fr,fi,fi/FPS),0,255).astype(np.uint8).tobytes())
        if fi%150==0: print(fi,flush=True)
    enc.stdin.close(); enc.wait()
    SR=48000
    v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','r1.mov','-t',str(END),'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout,np.float32).reshape(-1,2).copy()
    pop=np.load('/home/user/veg_bot/scenarii/rils1_montazh/stok/zvuk_pop_A2.npy')
    for t0 in (3.96,4.24,11.84,12.70,14.18):   # щелчок Лилы — только на появление картинок
        i=int(t0*SR); v[i:i+len(pop)]+=pop[:,None]
    np.clip(v,-1,1).astype(np.float32).tofile('a40.f32')
    subprocess.run(['ffmpeg','-v','error','-y','-i','v_'+OUT,'-f','f32le','-ar',str(SR),'-ac','2','-i','a40.f32','-c:v','copy','-c:a','aac','-b:a','192k','-shortest',OUT])
    print('ok',OUT)
