# Рилс 1, 0–39 с, стиль «кружок + страничка» (17.12)
import os
src=open('rr.py').read().split('# ---------- кадры')[0].replace("vid=subprocess.Popen(","vid=None and subprocess.Popen(")
exec(src)
DUR=float(os.environ.get('DUR','39.1')); T_START=float(os.environ.get('TS','0')); N=int(DUR*FPS)
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
# ---- субтитры (утверждённые) ----
def textlayer(s,size,var,cy,fill=250):
    f=ImageFont.truetype(FONT,size); f.set_variation_by_name(var)
    d0=ImageDraw.Draw(Image.new('L',(9,9))); b=d0.textbbox((0,0),s,font=f); xb=d0.textbbox((0,0),'x',font=f)
    tw=b[2]-b[0]; x0=W/2-tw/2; xh=xb[3]-xb[1]; top=cy-xh/2
    L=Image.new('L',(W,H),0); ImageDraw.Draw(L).text((x0-b[0],top-xb[1]),s,font=f,fill=255)
    pad=int(12*size/44)
    M=Image.new('L',(W,H),0); ImageDraw.Draw(M).rounded_rectangle([x0-6,top-pad,x0+tw+6,top+xh+pad],radius=14,fill=255)
    sh=np.clip(np.asarray(M.filter(ImageFilter.GaussianBlur(13)),np.float32)/255*1.25,0,1)*0.88
    return np.asarray(L,np.float32)/255,sh
STC={}
def subtitle(cv,s,cy,op=1.0):
    k=(s,int(cy))
    if k not in STC:
        if len(STC)>40: STC.clear()
        STC[k]=textlayer(s,44,'Bold',int(cy))
    a,sh=STC[k]; sh=sh*op; a=a*op
    cv[:]=cv*(1-sh[...,None]); cv[:]=cv*(1-a[...,None])+250*a[...,None]
SUBR=1500   # субтитры в комнате: на уровне груди, где был заголовок
CH=[(2.94,'что-то недорогое'),(3.84,'по цене свечки'),(4.78,'но реально стоящее'),(5.98,'досмотри это видео'),(6.88,'до конца'),
(7.48,'и увидишь,'),(8.26,'как я решу'),(8.84,'твою проблему'),(9.94,'так, вариант первый'),(11.22,'для тех, кто любит'),
(11.84,'покопаться в себе,'),(12.70,'визуальное искусство'),(14.06,'и психотерапию'),(15.38,'метафорические'),(15.98,'женские карты'),
(17.42,'все иллюстрации'),(18.28,'ручная работа'),(19.44,'без использования ИИ'),(21.14,'эта метафорическая колода'),
(22.50,'отличается от всех'),(24.18,'существующих'),(24.94,'метафорических колод'),(25.94,'тем, что'),(27.00,'она работает онлайн'),
(28.38,'можно сделать расклад'),(29.98,'в закрытую,'),(30.72,'можно сделать расклад'),(31.60,'в открытую'),(32.68,'и все расклады'),
(33.94,'сохраняются'),(34.82,'плюс первая неделя'),(35.62,'использования бесплатно'),(36.96,'стоят карты'),(37.68,'всего 15 долларов')]
WD=[w for s_ in SUBS['segments'] for w in s_['words']]
def endof(a,b):
    ws=[w for w in WD if a-0.01<=w['start']<b]; return ws[-1]['end'] if ws else b
CHE=[]
for i,(a,s) in enumerate(CH):
    nb=CH[i+1][0] if i+1<len(CH) else DUR
    CHE.append((a,min(nb,endof(a,nb)+0.5),s))
def cur_sub(t):
    for a,b,s in CHE:
        if a-0.03<=t<b: return s
    return ''
# ---- заголовок: «что подарить на Новый Год» мелко, «ПОДРУГЕ» крупно ----
TL1=textlayer('что подарить на Новый Год',44,'Bold',1400)
TL2=textlayer('ПОДРУГЕ',96,'ExtraBold',1490)
def title(cv,t):
    op=min(1,t/0.2)*(1 if t<2.84 else max(0,(2.94-t)/0.1))
    for a,sh in (TL1,TL2):
        cv[:]=cv*(1-sh[...,None]*op); cv[:]=cv*(1-a[...,None]*op)+250*a[...,None]*op
# ---- голова для кружка: только волосы и лицо ----
SEGM=vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path=P+'models/multi.tflite'),output_confidence_masks=True))
PM=[None]
def headmask(fr):
    s8=np.ascontiguousarray(cv2.resize(fr,(540,960),interpolation=cv2.INTER_AREA).astype(np.uint8))
    cm=SEGM.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=s8)).confidence_masks
    pa=(cm[1].numpy_view().squeeze()+cm[3].numpy_view().squeeze()).astype(np.float32)
    PM[0]=pa if PM[0] is None else PM[0]*0.35+pa*0.65
    pa=np.clip((PM[0]-0.35)/0.12,0,1)
    n_,lab,st_,_=cv2.connectedComponentsWithStats((pa>0.5).astype(np.uint8),8)
    if n_>1: big=1+np.argmax(st_[1:,cv2.CC_STAT_AREA]); pa=pa*cv2.dilate((lab==big).astype(np.uint8),np.ones((7,7),np.uint8))
    return cv2.resize(cv2.GaussianBlur(pa,(0,0),1.0),(W,H),interpolation=cv2.INTER_LINEAR)
# ---- страничка ----
bgp=subprocess.Popen(['ffmpeg','-v','error','-stream_loop','-1','-i',P+'vid16/clip/paper/bg_full4.mp4','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
def nextbg(): return np.frombuffer(bgp.stdout.read(W*H*3),np.uint8).reshape(H,W,3).astype(np.float32)
cx,cy,R=540,425,175
FCX=370.0; S_END=2*R/900; FCY=(R+22)/S_END+565; FR0=450.0
SUBC=(cy+R+7+700)//2-10
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
k=434/PW
ph=cv2.resize(PHONE[0],None,fx=k,fy=k,interpolation=cv2.INTER_AREA),cv2.resize(PHONE[1],None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
ps=cv2.resize(psh,None,fx=k,fy=k); smk=cv2.resize(SCM,None,fx=k,fy=k); pw=ph[1].shape[1]; QX=(W-pw)//2; QY=700
def card_spr(i):
    c=CARDS[i][0]; kk=430/c.shape[1]; c=cv2.resize(c,None,fx=kk,fy=kk,interpolation=cv2.INTER_AREA)
    m=np.ones(c.shape[:2],np.float32); m[:2]=m[-2:]=0; m[:,:2]=m[:,-2:]=0; return c,cv2.GaussianBlur(m,(0,0),0.7)
CSP=[card_spr(i) for i in range(4)]
def put_card(cv,i,dy,op=1):
    c,m=CSP[i]; x=(W-c.shape[1])//2
    paste(cv,np.zeros_like(c)+np.float32([6,10,24]),cv2.GaussianBlur(m,(0,0),14)*0.55,x+8,QY+dy+18,op); paste(cv,c,m,x,QY+dy,op)
def put_phone(cv,t,dy):
    sc_=scr_frame(t)
    paste(cv,np.zeros(ph[0].shape,np.float32)+np.float32([6,10,24]),ps,QX+8,QY+dy+18); paste(cv,*ph,QX,QY+dy)
    if sc_ is not None:
        sc_=cv2.resize(sc_,(int(SW*k),int(SH*k)),interpolation=cv2.INTER_AREA)
        paste(cv,sc_,smk[:sc_.shape[0],:sc_.shape[1]],QX+int(BZ*k),QY+dy+int(BZ*k))
BOXP=load(ST+'box_sad.webp',h=640)
def put_box(cv,dy):
    put_at(cv,BOXP,W/2,QY+320+dy,1,0,1,shadow=0.5)
def ease(u): u=min(max(u,0),1); return 1-(1-u)**3
def eio(u): u=min(max(u,0),1); return u*u*(3-2*u)
def easein(u): u=min(max(u,0),1); return u*u*u
TT=17.45
def page(fr,t):
    """кадр со страничкой: кружок с ней + переход"""
    a=t-TT
    ua=ease(a/0.22); r=900+(FR0-900)*ua
    ub=eio((a-0.22)/0.8); sc=1+(S_END-1)*ub
    ccx=FCX+(cx-FCX)*ub; ccy=FCY+(cy-FCY)*ub; rr_=r*sc
    M=np.float32([[sc,0,ccx-FCX*sc],[0,sc,ccy-FCY*sc]])
    f=cv2.warpAffine(fr,M,(W,H),flags=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR)
    mm=cv2.warpAffine(headmask(fr),M,(W,H))
    cv=nextbg()
    ringa=ease((a-0.12)/0.15)
    ci=Image.new('L',(W,H),0); ImageDraw.Draw(ci).ellipse((ccx-rr_,ccy-rr_,ccx+rr_,ccy+rr_),fill=255)
    CI=np.asarray(ci.filter(ImageFilter.GaussianBlur(0.8)),np.float32)/255
    rg=Image.new('L',(W,H),0); ImageDraw.Draw(rg).ellipse((ccx-rr_-7,ccy-rr_-7,ccx+rr_+7,ccy+rr_+7),outline=255,width=7)
    sh_=Image.new('L',(W,H),0); ImageDraw.Draw(sh_).ellipse((ccx-rr_-7,ccy-rr_+11,ccx+rr_+7,ccy+rr_+25),fill=90)
    SA=np.asarray(sh_.filter(ImageFilter.GaussianBlur(30)),np.float32)/255*0.6*ringa
    cv=cv*(1-SA[...,None])+np.float32([60,0,30])*SA[...,None]
    RG=np.asarray(rg.filter(ImageFilter.GaussianBlur(0.7)),np.float32)/255*ringa
    cv=cv*(1-RG[...,None])+255*RG[...,None]
    # что стоит в «окне» под кружком
    if t<21.14:
        e=ease((a-0.6)/0.6); dy=int((1-e)*1300) if e<1 else 0
        if e>0:
            idx=min(3,max(0,int((t-17.42)/0.93))); tl=t-17.42-idx*0.93
            if tl<0.12 and idx>0: put_card(cv,idx-1,dy); put_card(cv,idx,dy,tl/0.12)
            else: put_card(cv,idx,dy)
    elif t<34.87:
        u=t-21.14
        if u<0.35: put_card(cv,3,int(easein(u/0.35)*1300))
        put_phone(cv,t,int((1-ease((u-0.1)/0.5))*1300))
    else:
        u=t-34.87
        if u<0.35: put_phone(cv,t,int(easein(u/0.35)*1300))
        e=ease((u-0.1)/0.5)
        if e>0: put_box(cv,int((1-e)*1300))
    up=np.clip((ccy+rr_*0.3-yy)/30,0,1)
    AL=np.maximum(CI,mm*up)
    cv=f*AL[...,None]+cv*(1-AL[...,None])
    suby=SUBR+(SUBC-SUBR)*ub
    return cv,suby
# ---- комната: предметы на уровне груди, низ — 1450 ----
OB=1450
FALL=[(200,-250,25,0,0.85),(880,-700,-25,1,0.75),(560,-1250,15,2,0.85),(760,-200,0,0,0.8),(140,-1500,0,1,0.9),(950,-1350,0,2,0.8)]
GXS=[260,540,815]; GS=0.55; GOB=440; BOXB=485
GSZ=[(351,380),(343,266),(348,333)]
NUMF=ImageFont.truetype(P+'fonts/PlayfairDisplay-Italic%5Bwght%5D.ttf',70); NUMF.set_variation_by_axes([600])
NC={}
def numlabel(cv,k,x,base,sc,op):
    if op<=0: return
    if k not in NC:
        L=Image.new('L',(140,140),0); ImageDraw.Draw(L).text((70,70),str(k+1),font=NUMF,fill=255,anchor='mm')
        a=np.asarray(L,np.float32)/255; sh=np.clip(cv2.GaussianBlur(cv2.dilate(a,np.ones((9,9))),(0,0),9)*1.3,0,1)*0.75
        NC[k]=(a,sh)
    a,sh=NC[k]; w,h=GSZ[k]
    cx=int(x-0.5*w*sc-10) if k==0 else int(x+0.5*w*sc+10); cy=int(base-(h-30)*sc+8)
    x0,y0=cx-70,cy-70
    if x0<0 or y0<0 or x0+140>W: return
    reg=cv[y0:y0+140,x0:x0+140]
    reg[:]=reg*(1-sh[...,None]*op); reg[:]=reg*(1-a[...,None]*op)+np.float32([255,250,240])*a[...,None]*op
def room(fr,m,t):
    cv=fr.copy()
    if t<2.94:   # крючок: подарки падают позади неё
        for x,y0,vx,kind,s in FALL:
            y=y0+350*t+260*t*t; put_at(cv,GFULL[kind],x+vx*t,y,s*1.1,vx*t*3,shadow=0.4)
        paste(cv,fr,m,0,0)
        title(cv,t)
    elif t<5.98:  # свечка качается, потом зачёркнута
        if t>=3.24:
            u=t-3.24; s=ease(u/0.18)
            ang=22*math.sin(2*math.pi*1.4*u)*math.exp(-0.7*u)
            r_,a_,c_=xform(CANDLE[0],CANDLE[1],s*0.58,ang,(115.0,-90.0))
            paste(cv,r_,a_,540-c_,1190-52-c_)
            if t>=4.86:
                q1=min(1,(t-4.86)/0.25); q2=min(1,max(0,(t-5.20)/0.22))
                ov=np.zeros((H,W),np.float32); x0,y0_,x1,y1_=440,1200,640,1450
                cv2.line(ov,(x0,y0_),(int(x0+(x1-x0)*q1),int(y0_+(y1_-y0_)*q1)),1.0,18,cv2.LINE_AA)
                if q2>0: cv2.line(ov,(x1,y0_),(int(x1+(x0-x1)*q2),int(y0_+(y1_-y0_)*q2)),1.0,18,cv2.LINE_AA)
                ov=cv2.GaussianBlur(ov,(0,0),1.2); cv[:]=cv*(1-ov[...,None])+np.float32([220,30,50])*ov[...,None]
    elif t<11.5:  # три подарка; первый выходит в середину
        e=ease((t-9.94)/0.4) if t>=9.94 else 0
        fo=1-max(0,(t-11.2)/0.3)
        for kk in (0,1,2):
            t0=(6.06,6.44,6.88)[kk]
            if t<t0: continue
            u=t-t0; sc=ease(u/0.2)*(1+0.15*math.sin(min(u/0.35,1)*math.pi))*GS
            x,base,op,ang=GXS[kk],GOB+4*math.sin(t*2.5+kk*2),1,2*math.sin(t*3+kk)
            if kk==0 and e>0: x=x+(W/2-x)*e; sc*=1+0.12*e; op=fo; x=x if e<1 else W/2
            elif kk==0: pass
            elif e>0: op=1-e
            if kk==1 and e>0: x=GXS[1]+e*260
            if op>0: gift(cv,kk,x,base,sc,ang,op); numlabel(cv,kk,x,base,sc,op*min(1,max(0,(u-0.15)/0.2)))
    elif 15.17<=t<TT:   # подарок снова появляется, вздрагивает, вместо него — коробка
        u=t-15.17
        bo=1-min(1,max(0,(u-0.7)/0.25))
        if bo>0:
            shv=6*math.sin(u*55)*(0.3<u<0.7); gs=GS*1.12*ease(u/0.2)
            gift(cv,0,W/2+shv*2,BOXB,gs,shv,bo,lop=0)
        if u>=0.7:
            e=ease((u-0.7)/0.4); put_at(cv,BOX,W/2,BOXB-130-8*e,0.34*(0.6+0.4*e),0,min(1,(u-0.7)/0.15),shadow=0.5)
            sparkles(cv,t,W/2,BOXB-125,130,140,16.2 if t<17.2 else 99)
        fl=max(0,1-abs(u-0.75)/0.2)
        if fl>0:
            g=np.exp(-(((xx-W/2)/240)**2+((yy-(BOXB-125))/200)**2))*fl*0.75; cv[:]=cv+(255-cv)*g[...,None]
    return cv
SPK=[]  # искорки
def sparkles(cv,t,cx,cy,rx,ry,t0):
    global SPK
    if t>=t0:
        for _ in range(12):
            a=rng.uniform(0,2*math.pi); SPK.append([cx+math.cos(a)*rx*rng.uniform(0.6,1.05),cy+math.sin(a)*ry*rng.uniform(0.6,1.05),math.cos(a)*rng.uniform(40,140),math.sin(a)*rng.uniform(40,140)-30,t,rng.uniform(0.7,1.4),rng.uniform(3,9),rng.integers(3)])
    m=np.zeros((H,W,3),np.float32); al=np.zeros((H,W),np.float32); keep=[]
    for p in SPK:
        u=t-p[4]
        if u>p[5]: continue
        keep.append(p); x=p[0]+p[2]*u; y=p[1]+p[3]*u; o=math.sin(math.pi*u/p[5])*(0.6+0.4*math.sin(u*20+p[0]))
        col=[(255,255,255),(255,226,150),(255,190,215)][p[7]]; r=p[6]
        cv2.circle(al,(int(x),int(y)),int(r*0.6)+1,o,-1,cv2.LINE_AA)
        cv2.line(al,(int(x-r*1.8),int(y)),(int(x+r*1.8),int(y)),o*0.8,1,cv2.LINE_AA); cv2.line(al,(int(x),int(y-r*1.8)),(int(x),int(y+r*1.8)),o*0.8,1,cv2.LINE_AA)
        cv2.circle(m,(int(x),int(y)),int(r*1.9)+1,col,-1)
    SPK=keep; al=np.clip(cv2.GaussianBlur(al,(0,0),0.8)*1.4,0,1)
    cv[:]=cv*(1-al[...,None])+m*al[...,None]


# ---- звук ----
def bell(f,d=1.2,g=-27):
    tt=np.arange(int(d*SR))/SR; env=np.exp(-tt*4.5)*np.minimum(1,tt/0.004)
    x=(np.sin(2*np.pi*f*tt)+0.35*np.sin(2*np.pi*2*f*tt)*np.exp(-tt*6)+0.12*np.sin(2*np.pi*2.76*f*tt)*np.exp(-tt*9))*env
    x=x/np.abs(x).max()*10**(g/20); return np.stack([x,x],1)
N_=lambda m:440*2**((m-69)/12)
add(3.24,bell(N_(79),g=-30)); add(4.86,bell(N_(72),g=-31))
for t0,m in ((6.06,84),(6.44,88),(6.88,91)): add(t0,bell(N_(m)))
add(9.94,bell(N_(84),g=-26))
add(15.17,bell(N_(84),g=-29))
for i,m in enumerate((84,88,91,96)): add(15.87+i*0.07,bell(N_(m),1.6,-29))
add(17.45,bell(N_(79),1.5,-30)); add(17.6,bell(N_(84),1.5,-31))
add(21.14,bell(N_(88),g=-30))
for i,m in enumerate((84,88,91,96)): add(34.87+i*0.07,bell(N_(m),1.6,-29))
OUT=os.environ.get('OUT','r1_krug.mp4')
vid=subprocess.Popen(['ffmpeg','-v','error','-ss',str(T_START),'-i','r1.mov','-frames:v',str(N),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
     '-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','v_'+OUT],stdin=subprocess.PIPE)
for fi in range(N):
    t=T_START+fi/FPS
    raw=vid.stdout.read(W*H*3)
    if len(raw)<W*H*3: break
    fr=np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(np.float32)
    if t<TT:
        m=mask(int(t*FPS)); cv=room(fr,m,t); suby=SUBR
    else:
        cv,suby=page(fr,t)
    s_=cur_sub(t)
    if s_ and t>=2.94: subtitle(cv,s_,int(suby))
    enc.stdin.write(np.clip(cv,0,255).astype(np.uint8).tobytes())
    if fi%150==0: print(fi,flush=True)
enc.stdin.close(); enc.wait()
voice=readwav('r1.mov')[int(T_START*SR):int((T_START+DUR)*SR)]; L=len(voice); mix=voice+SFX[int(T_START*SR):int(T_START*SR)+L]
np.clip(mix,-1,1).astype(np.float32).tofile('a_'+OUT+'.f32')
subprocess.run(['ffmpeg','-v','error','-y','-i','v_'+OUT,'-f','f32le','-ar',str(SR),'-ac','2','-i','a_'+OUT+'.f32','-c:v','copy','-c:a','aac','-b:a','192k','-shortest',OUT])
print('ok',OUT)
