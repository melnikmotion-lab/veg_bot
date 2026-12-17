import sys, subprocess, numpy as np, random, math, cv2
sys.path.insert(0,'../viz')
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
import os
W,H=1080,1920; FPS=25; T0=162.4; DUR=float(os.environ.get('DUR','19.6')); N=int(DUR*FPS)
SRC='../IMG_4474.MOV'; SCR='../ScreenRecording_12-16-2026 13-51-43_1.MP4'; S0=148
# --- SDR -> HLG (bt2020), белый SDR = 75% HLG
M=np.array([[0.6274,0.3293,0.0433],[0.0691,0.9195,0.0114],[0.0164,0.0880,0.8956]],np.float32)
def hlg(x):
    a,b,c=0.17883277,0.28466892,0.55991073
    x=np.maximum(x,0); return np.where(x<=1/12,np.sqrt(3*x),a*np.log(np.maximum(12*x-b,1e-6))+c)
LUT=None
def sdr2hlg(rgb8):
    v=rgb8.astype(np.float32)/255; lin=np.where(v<=0.04045,v/12.92,((v+0.055)/1.055)**2.4)
    l2=lin@M.T; return hlg(l2*0.50).astype(np.float32)
def layer(im):  # PIL RGBA -> (rgb_hlg premult, a)
    a=np.asarray(im,np.uint8); al=a[...,3:4].astype(np.float32)/255
    return sdr2hlg(a[...,:3])*al, al
def over(cv,x,y,rgbp,al):
    h,w=al.shape[:2]; x0,y0=max(x,0),max(y,0); x1,y1=min(x+w,W),min(y+h,H)
    if x1<=x0 or y1<=y0: return
    r=rgbp[y0-y:y1-y,x0-x:x1-x]; a=al[y0-y:y1-y,x0-x:x1-x]
    cv[y0:y1,x0:x1]=r+cv[y0:y1,x0:x1]*(1-a)
# --- фон (вариант 1)
g=Image.open('bg2d.png').convert('RGBA')
DY=int(os.environ.get('DY','0')); cx,cy,R,pop=540,425+DY,175,24; SPAN=1080; s=2*R/SPAN; P=0
circ=Image.new('L',(W,H),0); ImageDraw.Draw(circ).ellipse((cx-R,cy-R,cx+R,cy+R),fill=255)
sh=Image.new('RGBA',(W,H),(60,0,30,0)); sh.putalpha(circ.point(lambda v:90 if v else 0)); g.alpha_composite(sh.filter(ImageFilter.GaussianBlur(30)),(0,18))
rl=Image.new('RGBA',(W,H),(0,0,0,0)); ImageDraw.Draw(rl).ellipse((cx-R-7,cy-R-7,cx+R+7,cy+R+7),outline=(255,255,255,0),width=7)
SHI=np.asarray(sh.filter(ImageFilter.GaussianBlur(30)),np.float32); SHI=np.roll(SHI,18,0); SHA=SHI[...,3:4]/255; SHC=SHI[...,:3]
BGV=os.environ.get('BGV','neb/bg20.mp4')
bgp=subprocess.Popen(['ffmpeg','-loglevel','error','-i',BGV,'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
def nextbg():
    a=np.frombuffer(bgp.stdout.read(W*H*3),np.uint8).reshape(H,W,3).astype(np.float32)
    return sdr2hlg((a*(1-SHA)+SHC*SHA).astype(np.uint8))
fr=rl.crop((0,cy,W,cy+R+10)); RINGF=layer(fr)
circA=(np.asarray(circ,np.float32)/255)[...,None]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); up=np.clip((cy+R*0.3-yy)/30,0,1)[...,None]  # голова выходит только сверху, края мягкие
# --- бумажная рамка вокруг кружка
FRAME=os.environ.get('FRAME','')
FR=None
if FRAME and not FRAME.endswith('.png'):
    MG=90; S=2*(R+MG); c0=S/2
    gy,gx=np.mgrid[0:S,0:S].astype(np.float32)-c0; rr=np.sqrt(gx*gx+gy*gy); th=np.arctan2(gy,gx)
    rng_=np.random.default_rng(3); noise=cv2.GaussianBlur(rng_.normal(0,1,(S,S)).astype(np.float32),(0,0),1.2)
    def aa(d): return np.clip(d+0.5,0,1)
    rgb=np.zeros((S,S,3),np.float32); al=np.zeros((S,S),np.float32)
    def lay(col,a):
        global rgb,al
        a=a[...,None]; rgb=rgb*(1-a)+np.array(col,np.float32)*a; al=al+(1-al)*a[...,0]
    if FRAME=='1':
        out=R+16; wob=out+1.2*np.sin(th*7+1)+0.8*np.sin(th*13)   # чуть неровный край, как ножницами
        ring=aa(wob-rr)
        sh_=cv2.GaussianBlur(ring,(0,0),9); sh_=np.roll(np.roll(sh_,10,0),5,1)*0.5
        lay((14,30,52),sh_)
        lay((251,248,242),ring); rgb+=noise[...,None]*4*ring[...,None]
    else:
        n=26; out=R+34+5*np.cos(th*n)          # волнистый край
        ring=aa(out-rr)
        sh_=cv2.GaussianBlur(ring,(0,0),9); sh_=np.roll(np.roll(sh_,10,0),5,1)*0.5
        lay((14,30,52),sh_)
        lay((185,105,130),ring)                                   # тонкий тёмный контур
        inner=aa(out-1.8-rr); base=np.array([244,186,203],np.float32)
        lay(base,inner); rgb+=noise[...,None]*6*inner[...,None]
        # дырочки кружева
        for k in range(n):
            a_=(k+0.5)*2*np.pi/n; px,py=(R+27)*np.cos(a_),(R+27)*np.sin(a_)
            dd=np.sqrt((gx-px)**2+(gy-py)**2); lay((255,240,245),aa(3.2-dd))
        gold=aa(1.6-np.abs(rr-(R+12))); lay((205,160,80),gold)
        gold2=aa(1.0-np.abs(rr-(R+4))); lay((205,160,80),gold2)
    img=Image.fromarray(np.dstack([np.clip(rgb,0,255),al*255]).astype(np.uint8),'RGBA')
    FR=(int(cx-c0),int(cy-c0),layer(img))
if FRAME.endswith('.png'):
    fx,fy,fr=[float(v) for v in os.environ['FRG'].split(',')]
    a=cv2.imread(FRAME,cv2.IMREAD_UNCHANGED).astype(np.float32); k=(R+float(os.environ.get('FRI','4')))/fr
    a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
    al=a[...,3]/255; sh_=np.roll(np.roll(cv2.GaussianBlur(al,(0,0),8),10,0),5,1)*0.45
    rgb=a[...,2::-1]*al[...,None]; A=al+(1-al)*sh_; rgb=rgb+np.array((14,30,52),np.float32)*(sh_*(1-al))[...,None]
    rgb=rgb/np.maximum(A,1e-4)[...,None]
    img=Image.fromarray(np.dstack([np.clip(rgb,0,255),A*255]).astype(np.uint8),'RGBA')
    FR=(int(round(cx-fx*k)),int(round(cy-fy*k)),layer(img))
# --- телефон
pw=390; sw=pw; shh=int(sw*2532/1170); b=int(pw*0.045); r=int(pw*0.16); PW,PH=sw+2*b,shh+2*b
body=Image.new('RGBA',(PW+10,PH),(0,0,0,0)); d=ImageDraw.Draw(body)
d.rounded_rectangle((PW-4,int(PH*.22),PW+6,int(PH*.33)),4,fill=(40,40,44))
d.rounded_rectangle((0,0,PW-1,PH-1),r,fill=(28,28,30)); d.rounded_rectangle((3,3,PW-4,PH-4),r-3,outline=(95,95,100),width=3)
smask=Image.new('L',(sw,shh),0); ImageDraw.Draw(smask).rounded_rectangle((0,0,sw-1,shh-1),r-b,fill=255)
SM=(np.asarray(smask,np.float32)/255)[...,None]
isl=Image.new('RGBA',(PW+10,PH),(0,0,0,0)); iw=int(sw*0.3); ih=int(sw*0.085)
ImageDraw.Draw(isl).rounded_rectangle((b+sw//2-iw//2,b+int(sw*0.03),b+sw//2+iw//2,b+int(sw*0.03)+ih),ih//2,fill=(0,0,0))
BODY=layer(body); ISL=layer(isl)
psh=Image.new('RGBA',(PW+210,PH+200),(0,0,0,0)); t2=Image.new('RGBA',body.size,(0,0,0,0)); t2.putalpha(body.split()[3].point(lambda v:120 if v else 0)); psh.paste(t2,(100,100))
psh=Image.new('RGBA',(PW+80,PH+80),(0,0,0,0)); t2=Image.new('RGBA',body.size,(3,6,14,0)); t2.putalpha(body.split()[3].point(lambda v:150 if v else 0)); psh.paste(t2,(40,40))
PSH=layer(psh.filter(ImageFilter.GaussianBlur(14)))
PX=(W-body.width)//2; PY=700+DY
cs=Image.new('RGBA',(W,H),(140,60,95,0)); cm=Image.new('L',(W,H),0); dm=ImageDraw.Draw(cm)
dm.ellipse((PX-30,PY+PH-40,PX+PW+60,PY+PH+20),fill=60); cm=cm.filter(ImageFilter.GaussianBlur(18))
cm2=Image.new('L',(W,H),0); ImageDraw.Draw(cm2).ellipse((PX+8,PY+PH-14,PX+PW+2,PY+PH+12),fill=140); cm=Image.fromarray(np.maximum(np.asarray(cm),np.asarray(cm2.filter(ImageFilter.GaussianBlur(7)))))
cs.putalpha(cm); CSH=layer(cs)
# снежный холмик у низа телефона: телефон стоит в снегу
mo=Image.new('RGBA',(W,H),(246,236,242,0)); mm=Image.new('L',(W,H),0); dmm=ImageDraw.Draw(mm)
for x0,x1,top in [(-60,90,-16),(60,230,-24),(190,330,-14),(300,PW+70,-20)]:
    dmm.ellipse((PX+x0,PY+PH+top,PX+x1,PY+PH+70),fill=255)
mo.putalpha(mm.filter(ImageFilter.GaussianBlur(5))); MOUND=layer(mo)
# --- снег и блёстки
random.seed(1); flakes=[]
def disc(rad,bl):
    S=int(2*rad+4*bl+4); sp=Image.new('L',(S,S),0); ImageDraw.Draw(sp).ellipse((S/2-rad,S/2-rad,S/2+rad,S/2+rad),fill=255)
    return np.asarray(sp.filter(ImageFilter.GaussianBlur(bl)),np.float32)/255
def crystal(size):
    k=4; S=int(size*2.4)*k; im=Image.new('L',(S,S),0); d=ImageDraw.Draw(im); c=S/2; Ln=size*k
    for j in range(6):
        a=j*math.pi/3; ex,ey=c+Ln*math.cos(a),c+Ln*math.sin(a); d.line((c,c,ex,ey),fill=255,width=max(k,int(size*k/7)))
        for q in (0.45,0.7):
            px,py=c+Ln*q*math.cos(a),c+Ln*q*math.sin(a)
            for sgn in (-1,1):
                b2=a+sgn*math.pi/4; d.line((px,py,px+Ln*0.25*math.cos(b2),py+Ln*0.25*math.sin(b2)),fill=255,width=max(k,int(size*k/9)))
    im=im.resize((S//k,S//k),Image.LANCZOS).filter(ImageFilter.GaussianBlur(0.4))
    return np.asarray(im,np.float32)/255
def star(size):
    S=int(size*2+6); im=Image.new('L',(S,S),0); d=ImageDraw.Draw(im); c=S/2
    d.polygon([(c,c-size),(c+size*0.12,c-size*0.12),(c+size,c),(c+size*0.12,c+size*0.12),(c,c+size),(c-size*0.12,c+size*0.12),(c-size,c),(c-size*0.12,c-size*0.12)],fill=255)
    im=im.filter(ImageFilter.GaussianBlur(0.8)); g2=Image.new('L',(S,S),0); ImageDraw.Draw(g2).ellipse((c-size*0.35,c-size*0.35,c+size*0.35,c+size*0.35),fill=255)
    return np.maximum(np.asarray(im,np.float32),np.asarray(g2.filter(ImageFilter.GaussianBlur(size*0.25)),np.float32))/255
GOLD=sdr2hlg(np.array([[[255,205,110]]],np.uint8))[0,0]; ROSE=sdr2hlg(np.array([[[200,120,155]]],np.uint8))[0,0]
WH=sdr2hlg(np.array([[[255,255,255]]],np.uint8))[0,0]; YEL=sdr2hlg(np.array([[[255,238,170]]],np.uint8))[0,0]
def glint(size):
    S=int(size*5+8); im=Image.new('L',(S,S),0); d=ImageDraw.Draw(im); c=S/2
    for ang,ln in ((0,2.4),(90,2.4),(45,1.0),(135,1.0)):
        a_=math.radians(ang); d.line((c-ln*size*math.cos(a_),c-ln*size*math.sin(a_),c+ln*size*math.cos(a_),c+ln*size*math.sin(a_)),fill=150 if ln<2 else 255,width=2)
    r1=np.asarray(im.filter(ImageFilter.GaussianBlur(0.7)),np.float32)/255
    # лучи тают к концам
    yy,xx=np.mgrid[0:S,0:S]; rr_=np.hypot(xx-c,yy-c)/(2.4*size); r1*=np.clip(1-rr_,0,1)**1.5
    st=np.zeros((S,S),np.float32); s0=star(size); o=(S-s0.shape[0])//2; st[o:o+s0.shape[0],o:o+s0.shape[1]]=s0
    return np.maximum(r1,st)
def halo(sp):
    S=sp.shape[0]; P_=8; big=np.pad(sp,P_); g_=cv2.GaussianBlur(big,(0,0),3.5)
    return np.clip(np.maximum(big,g_*0.9),0,1)
GLF=glint(7)
# мелкий снег
for _ in range(90):
    sp=disc(random.uniform(2,3.8),0.6); sp=(sp*random.uniform(.75,1))[...,None]
    flakes.append(dict(k='d',x=random.uniform(0,W),y=random.uniform(0,H),v=random.uniform(30,55),A=random.uniform(10,25),w=random.uniform(.4,.9),ph=random.uniform(0,6.28),sp=sp,f=0))
# снежинки, кружатся: качаются в стороны, вращаются и переворачиваются
for cnt,rr,v,front in [(26,(11,17),(45,70),0),(14,(18,26),(65,90),0)]:
    for _ in range(cnt):
        flakes.append(dict(k='c',x=random.uniform(0,W),y=random.uniform(0,H),v=random.uniform(*v),A=random.uniform(30,70),w=random.uniform(.5,1.0),ph=random.uniform(0,6.28),
          rot=random.uniform(-90,90),ph2=random.uniform(0,6.28),w2=random.uniform(.8,1.6),sp=halo(crystal(random.uniform(*rr))),al=1.0,gph=random.uniform(0,6.28),gw=random.uniform(.7,1.4),f=front))
# тёплые огоньки света, медленно плывут
lights=[]
for _ in range(12):
    lights.append(dict(x=random.uniform(0,W),y=random.uniform(0,H),v=random.uniform(12,25),sp=disc(random.uniform(14,30),10)[...,None],ph=random.uniform(0,6.28),w=random.uniform(.6,1.2)))
TOP=np.load('snowtop.npy'); glit=[]
for _ in range(160):
    gx=random.uniform(10,W-10); gy=TOP[int(gx)]+random.uniform(4,170)
    glit.append(dict(x=gx,y=gy,sp=(glint(random.uniform(4,8)) if random.random()<0.6 else disc(random.uniform(1.5,2.5),0.4))[...,None],ph=random.uniform(0,6.28),w=random.uniform(1.5,4),c=WH))
stars=[]
for _ in range(18):
    sz=random.uniform(6,12); stars.append(dict(x=random.uniform(40,W-40),y=random.uniform(150,1500),sp=glint(sz)[...,None],ph=random.uniform(0,6.28),w=random.uniform(1.2,2.4),c=WH))
random.seed(11); dots=[]
for _ in range(120):
    rr=random.choice([random.uniform(2,3.5)]*3+[random.uniform(4,7)])
    sp=disc(rr,rr*0.35)[...,None]; G=halo(disc(rr*1.6,rr*0.8))[...,None]
    dots.append(dict(x=random.uniform(0,W),y=random.uniform(0,H),v=random.uniform(35,75),A=random.uniform(10,35),w=random.uniform(.4,.9),ph=random.uniform(0,6.28),
      sp=sp,G=G,al=random.uniform(.55,.95),gph=random.uniform(0,6.28),gw=random.uniform(.5,1.2)))
def snow(cv,t,front):
    if os.environ.get('DOTS'):
        if front: return
        for f in dots:
            S=f['sp'].shape[0]; y=(f['y']+f['v']*t)%(H+60)-30; x=f['x']+f['A']*math.sin(f['ph']+t*f['w'])
            kg=max(0,math.sin(f['gph']+t*f['gw']))**10      # иногда вспыхивает
            a_=f['sp']*min(1,f['al']+0.5*kg); over(cv,int(x-S/2),int(y-S/2),a_*WH,a_)
            if kg>0.05: g_=f['G']*kg*0.8; G=g_.shape[0]; over(cv,int(x-G/2),int(y-G/2),g_*WH,g_)
        return
    if os.environ.get('NOSNOW'): return
    if not front:
        for s_ in []:
            k=max(0,math.sin(s_['ph']+t*s_['w']))**3
            if k>0.03: a_=s_['sp']*k; S=a_.shape[0]; over(cv,int(s_['x']-S/2),int(s_['y']-S/2),a_*s_['c'],a_)
        for s_ in stars:
            k=max(0,math.sin(s_['ph']+t*s_['w']))**3
            if k>0.02: a_=s_['sp']*k; S=a_.shape[0]; over(cv,int(s_['x']-S/2),int(s_['y']-S/2),a_*s_['c'],a_)
    for f in flakes:
        if f['f']!=front: continue
        S=f['sp'].shape[0]; y=(f['y']+f['v']*t)%(H+S+40)-S-20; x=f['x']+f['A']*math.sin(f['ph']+t*f['w'])
        if f['k']=='d': over(cv,int(x-S/2),int(y),f['sp']*WH,f['sp']); continue
        ang=f['ph']*30+f['rot']*t; sx=0.25+0.75*abs(math.cos(f['ph2']+t*f['w2']))
        c=S/2; Mx=cv2.getRotationMatrix2D((c,c),ang,1.0); Mx[0]*=sx; Mx[0,2]+=c*(1-sx)
        sp=cv2.warpAffine(f['sp'],Mx,(S,S),flags=cv2.INTER_LINEAR)[...,None]*f['al']
        sh_=sp*0.3; over(cv,int(x-S/2)+2,int(y)+3,sh_*ROSE,sh_); over(cv,int(x-S/2),int(y),sp*WH,sp)
        kg=max(0,math.sin(f['gph']+t*f['gw']))**12
        if kg>0.03: g_=GLF[...,None]*kg; G=g_.shape[0]; over(cv,int(x-G/2),int(y+S/2-G/2),g_*WH,g_)

# ===== снегопад с блёстками и лучи =====
RAYS=int(os.environ.get('RAYS','0'))
LX,LY=521,393; q=4; hq,wq=H//q,W//q
yq,xq=np.mgrid[0:hq,0:wq].astype(np.float32)
angq=np.arctan2(yq-LY/q,xq-LX/q); rq=np.hypot(xq-LX/q,yq-LY/q)*q
rng_=np.random.default_rng(5); NB=13
B_ang=np.sort(rng_.uniform(-math.pi,math.pi,NB)); B_w=rng_.uniform(0.025,0.07,NB); B_k=rng_.uniform(0.45,1.0,NB); B_ph=rng_.uniform(0,6.28,NB); B_sp=rng_.uniform(0.6,1.4,NB); B_len=rng_.uniform(900,1900,NB)
def raymap(t):
    R=np.zeros((hq,wq),np.float32)
    for j in range(NB):
        a=B_ang[j]; k=B_k[j]
        if RAYS==1: a=a+t*0.045
        elif RAYS==2: a=a+0.22*math.sin(t*2*math.pi/9)
        elif RAYS==3: k=k*(0.15+0.85*max(0,math.sin(t*B_sp[j]+B_ph[j]))**2)
        d=np.angle(np.exp(1j*(angq-a))).astype(np.float32)
        R+=k*np.exp(-(d/B_w[j])**2)*np.exp(-rq/B_len[j])*np.clip(rq/60,0,1)
    return cv2.resize(np.clip(R,0,1),(W,H),interpolation=cv2.INTER_LINEAR)
RAYC=sdr2hlg(np.array([[[255,246,250]]],np.uint8))[0,0]
def hlgc(rgb,boost): return np.minimum(sdr2hlg(np.array([[rgb]],np.uint8))[0,0]*boost,1.0)
PAL=[(255,255,255),(255,175,212),(165,205,255),(200,175,255),(170,245,222),(255,195,230)]   # белый, розовый, голубой, сиреневый, мятный — без жёлтого
random.seed(21); sflakes=[]
for layer_,cnt,(r0,r1),(v0,v1) in [('far',170,(6,9),(45,65)),('mid',90,(11,16),(65,90)),('near',26,(20,28),(95,130))]:
    for _ in range(cnt):
        rr=random.uniform(r0,r1)
        sp=disc(rr,max(0.8,rr*0.12)) if layer_!='near' else disc(rr,rr*0.2)
        S=sp.shape[0]; c=S/2
        ng=int(rr*1.6)+3; gl=[]
        for _ in range(ng):
            aa=random.uniform(0,6.28); dd=rr*math.sqrt(random.random())*0.85
            gl.append((c+dd*math.cos(aa),c+dd*math.sin(aa),(lambda c_: hlgc(c_,1.3 if c_==(255,255,255) else 1.05))(random.choice(PAL)),random.uniform(0,6.28),random.uniform(2,6),random.uniform(0.6,1.4)))
        shd=np.pad(f_sp:=sp,6); shd=cv2.GaussianBlur(shd,(0,0),max(1.5,rr*0.18)); shd=np.roll(shd,2,0)*0.38
        sflakes.append(dict(shd=shd[...,None],x=random.uniform(0,W),y=random.uniform(0,H),v=random.uniform(v0,v1),A=random.uniform(10,40),w=random.uniform(.3,.8),ph=random.uniform(0,6.28),sp=sp[...,None],S=S,gl=gl,rr=rr))
FWH=WH*1.0; SROSE=sdr2hlg(np.array([[[214,150,175]]],np.uint8))[0,0]
def dot(S,x,y,s):
    yy_,xx_=np.mgrid[0:S,0:S].astype(np.float32); return np.exp(-((xx_-x)**2+(yy_-y)**2)/(2*s*s))
def snowfall(cv,t,R):
    for f in sflakes:
        S=f['S']; y=(f['y']+f['v']*t)%(H+S+40)-S-20; x=f['x']+f['A']*math.sin(f['ph']+t*f['w'])
        ix,iy=int(x-S/2),int(y-S/2); inr=float(R[min(max(int(y),0),H-1),min(max(int(x),0),W-1)]) if R is not None else 0
        a=f['sp']; sh=f['shd']; over(cv,ix-6,iy-4,sh*SROSE,sh)        # еле заметная тень — чтобы снег был виден на светлом
        rgb=a*FWH; al=a.copy()
        for gx,gy,col,ph,w_,sz in f['gl']:
            k=max(0,math.sin(ph+t*w_))**2*(1.0+1.6*inr)
            if k<0.04: continue
            d_=dot(S,gx,gy,sz*(1+0.6*inr))[...,None]*min(k,1.0)
            rgb=rgb*(1-d_)+col*d_; al=np.maximum(al,d_)
        if inr>0.15:      # в луче снежинка светится
            g_=cv2.GaussianBlur(a[...,0],(0,0),max(2,f['rr']*0.5))[...,None]*min(1,inr)*0.5
            rgb=rgb+g_*WH*(1-al); al=np.maximum(al,g_)
        over(cv,ix,iy,rgb,al)
# --- субтитры
F='/usr/share/fonts/truetype/inter/Inter-SemiBold.ttf'
import glob; F=glob.glob('/usr/share/fonts/**/Inter*SemiBold*.[ot]tf',recursive=True)[0]
CH_=[(162.66,'это'),(163.28,'метафорическая'),(163.94,'колода'),(164.52,'отличается'),(165.32,'от всех'),(166.18,'существующих'),
(166.92,'метафорических'),(167.5,'колод'),(167.92,'тем, что'),(168.98,'она работает'),(169.76,'онлайн'),(171.14,'прямо'),(171.84,'в телефоне'),
(172.46,'в любой'),(172.68,'момент'),(173.24,'когда вам'),(173.72,'стало грустно'),(174.94,'или'),(177.80,'у вас'),(178.08,'возник'),
(178.34,'какой-то'),(178.78,'вопрос'),(179.6,'вы можете'),(180.0,'воспользоваться'),(180.72,'этой колодой')]
CE_=181.64
SY=(cy+R+7+PY)//2-30
GL=glint(11)[...,None]
SUB=[]
SF=int(os.environ.get('SF','50'))
for i,(a,tx) in enumerate(CH_):
    e=CH_[i+1][0] if i+1<len(CH_) else CE_+0.4
    if tx=='или': e=175.6
    sz=SF
    while True:
        f=ImageFont.truetype('../fonts/Mulish.ttf',sz); f.set_variation_by_name('ExtraBold')
        tw=ImageDraw.Draw(Image.new('L',(1,1))).textlength(tx,font=f)
        if tw<=470: break
        sz-=2
    hh=sz+40; im=Image.new('RGBA',(W,hh),(0,0,0,0)); x=(W-tw)/2
    sh=Image.new('L',(W,hh),0); ImageDraw.Draw(sh).text((x,14),tx,font=f,fill=255,stroke_width=5,stroke_fill=255)
    sh=sh.filter(ImageFilter.GaussianBlur(5)); shl=Image.new('RGBA',(W,hh),(15,20,40,0)); shl.putalpha(sh.point(lambda v:int(v*0.75)))
    im.alpha_composite(shl); ImageDraw.Draw(im).text((x,14),tx,font=f,fill=(255,255,255,255))
    SUB.append((a-T0,e-T0,layer(im),tw))
# --- сегментация
seg=vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path='/tmp/claude-0/s/947371704263/scratchpad/models/multi.tflite'),output_confidence_masks=True))
fw,fh=round(1080*s),round(1920*s); pp=round(P*s)
ox=int(round(cx-540*s-pp)); oy=int(round((cy-R-pop)-600*s))
me=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-ss',str(T0),'-t',str(DUR),'-i',SRC,'-vf',f'scale={fw}:{fh}:flags=lanczos:in_color_matrix=bt2020:in_range=tv,format=rgb48le','-f','rawvideo','-'],stdout=subprocess.PIPE)
sc=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-ss',str(S0),'-t',str(DUR),'-i',SCR,'-vf',f'fps={FPS},scale={sw}:{shh}:flags=lanczos,format=rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb48le','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
 '-vf','scale=out_color_matrix=bt2020:out_range=tv,format=yuv420p10le','-c:v','libx265','-preset','fast','-crf','18','-tag:v','hvc1',
 '-x265-params','colorprim=bt2020:transfer=arib-std-b67:colormatrix=bt2020nc:range=limited','-color_primaries','bt2020','-color_trc','arib-std-b67','-colorspace','bt2020nc',os.environ.get('OUT','v.mp4')],stdin=subprocess.PIPE)
def ease(u): u=min(max(u,0),1); return 1-(1-u)**3
for i in range(N):
    t=i/FPS
    raw=me.stdout.read(fw*fh*6); 
    if len(raw)<fw*fh*6: break
    fm=np.frombuffer(raw,np.uint16).reshape(fh,fw,3).astype(np.float32)/65535
    s8=np.ascontiguousarray((np.clip(fm,0,1)*255).astype(np.uint8))
    cm=seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=s8)).confidence_masks
    pa=(cm[1].numpy_view().squeeze()+cm[3].numpy_view().squeeze()).astype(np.float32)   # только волосы и лицо: руки и дверь остаются в круге
    PM=pa if i==0 else PM*0.35+pa*0.65          # сглаживание между кадрами — против ряби
    pa=np.clip((PM-0.35)/0.12,0,1)
    n_,lab,st_,_=cv2.connectedComponentsWithStats((pa>0.5).astype(np.uint8),8)
    if n_>1: big=1+np.argmax(st_[1:,cv2.CC_STAT_AREA]); keep=cv2.dilate((lab==big).astype(np.uint8),np.ones((7,7),np.uint8)); pa=pa*keep   # только сама фигура
    pa=cv2.GaussianBlur(pa,(0,0),1.0)
    ex=np.minimum(np.arange(fw),fw-1-np.arange(fw)).astype(np.float32); pa=pa*np.clip(ex/12,0,1)[None,:]   # мягко к краю кадра
    scr=np.frombuffer(sc.stdout.read(sw*shh*3),np.uint8).reshape(shh,sw,3)
    cv=nextbg()
    RM=raymap(t) if RAYS else None
    if RAYS: cv[:]=cv+(RAYC-cv)*(RM[...,None]*0.55)
    if os.environ.get('SNOWFALL'): snowfall(cv,t,RM)
    snow(cv,t,0)
    if FR: over(cv,FR[0],FR[1],*FR[2])
    h_,w_=fm.shape[:2]; reg=(slice(oy,oy+h_),slice(ox,ox+w_))
    A=np.maximum(circA[reg],pa[...,None]*up[reg])
    cv[reg]=fm*A+cv[reg]*(1-A)
    k=ease((t-0.3)/0.6); dy=int((1-k)*1300)
    if k>0:
        over(cv,PX-40+6,PY+dy-40+16,*PSH)
        over(cv,PX,PY+dy,*BODY)
        sr=sdr2hlg(scr); y0=PY+dy+b; x0=PX+b
        if y0<H:
            hh=min(shh,H-y0); cv[y0:y0+hh,x0:x0+sw]=sr[:hh]*SM[:hh]+cv[y0:y0+hh,x0:x0+sw]*(1-SM[:hh])
        over(cv,PX,PY+dy,*ISL)
    snow(cv,t,1)
    for a,e,L,tw in SUB:
        if a<=t<e and not os.environ.get("NOSUB"):
            over(cv,0,SY-30,*L)
    enc.stdin.write((np.clip(cv,0,1)*65535).astype('<u2').tobytes())
    if i%50==0: print(i,flush=True)
enc.stdin.close(); enc.wait()
