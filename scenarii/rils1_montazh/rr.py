# Рилс 1, первые 39 с: монтаж поверх видео Лилы. HOOK=A|B|C, DUR
import numpy as np,cv2,subprocess,os,math,json,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W,H,FPS=1080,1920,30
HOOK=os.environ.get('HOOK','A'); DUR=float(os.environ.get('DUR','39.1')); N=int(DUR*FPS)
OUT=os.environ.get('OUT','r1_%s.mp4'%HOOK)
P='/tmp/claude-0/s/947371704263/scratchpad/'; ST='/home/user/she-bot/static/'
FONT=P+'vid16/fonts/Mulish.ttf'
def font(sz):
    f=ImageFont.truetype(FONT,sz); f.set_variation_by_name('ExtraBold'); return f
PINK=(255,118,172); WHITE=(255,255,255)
rng=np.random.default_rng(7)

# ---------- спрайты ----------
def rgba(im):  # PIL RGBA -> rgb float, a float
    a=np.asarray(im).astype(np.float32); return a[...,:3],a[...,3]/255
def paste(cv,rgb,a,x,y,op=1.0):
    h,w=a.shape; x,y=int(round(x)),int(round(y))
    x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W),min(y+h,H)
    if x0>=x1 or y0>=y1: return
    aa=a[y0-y:y1-y,x0-x:x1-x,None]*op
    cv[y0:y1,x0:x1]=cv[y0:y1,x0:x1]*(1-aa)+rgb[y0-y:y1-y,x0-x:x1-x]*aa
def xform(rgb,a,s=1.0,ang=0.0,piv=None):
    h,w=a.shape; S=max(1,int(max(h,w)*s*1.5));
    if piv is None: piv=(w/2,h/2)
    M=cv2.getRotationMatrix2D(piv,ang,s); M[0,2]+=S/2-piv[0]; M[1,2]+=S/2-piv[1]
    r=cv2.warpAffine(rgb*a[...,None],M,(S,S),flags=cv2.INTER_LINEAR); al=cv2.warpAffine(a,M,(S,S),flags=cv2.INTER_LINEAR)
    r=r/np.maximum(al,1e-4)[...,None]; return r,al,S/2  # центр/опора в (S/2,S/2)
def put_at(cv,spr,cx,cy,s=1,ang=0,op=1,piv=None,shadow=0.0):
    r,a,c=xform(spr[0],spr[1],s,ang,piv)
    if shadow>0:
        sa=cv2.GaussianBlur(a,(0,0),10)*shadow; paste(cv,np.zeros_like(r)+np.float32([10,12,30]),sa,cx-c+6,cy-c+14,op)
    paste(cv,r,a,cx-c,cy-c,op)
def load(fn,w=None,h=None):
    im=cv2.imread(fn,cv2.IMREAD_UNCHANGED)
    if im.shape[2]==3: im=np.dstack([im,np.full(im.shape[:2],255,np.uint8)])
    if w or h:
        k=(w/im.shape[1]) if w else (h/im.shape[0]); im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC)
    im=im.astype(np.float32); return np.ascontiguousarray(im[...,2::-1]),np.clip(im[...,3]/255,0,1)

def text_spr(s,sz,fill=WHITE,stroke=0,sc=WHITE,sh=0.75,maxw=1000):
    f=font(sz)
    while f.getlength(s)>maxw and sz>30: sz-=4; f=font(sz)
    bb=f.getbbox(s); tw,th=bb[2]-bb[0]+2*stroke,bb[3]-bb[1]+2*stroke; pad=30
    im=Image.new('RGBA',(int(tw)+2*pad,int(th)+2*pad),(0,0,0,0)); d=ImageDraw.Draw(im)
    org=(pad-bb[0]+stroke,pad-bb[1]+stroke)
    shd=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(shd).text(org,s,font=f,fill=(20,14,40,255),stroke_width=stroke+5,stroke_fill=(20,14,40,255))
    shd=shd.filter(ImageFilter.GaussianBlur(7)); al=np.asarray(shd)[...,3].astype(np.float32)*sh
    shd.putalpha(Image.fromarray(al.astype(np.uint8)))
    d.text(org,s,font=f,fill=fill,stroke_width=stroke,stroke_fill=sc)
    out=Image.alpha_composite(shd,im); return rgba(out)

# небо — синий нарисованный фон (как в ролике-подарке)
sky=cv2.imread(P+'vid16/clip/paper/nebo.jpg')[:,:,::-1].astype(np.float32)
sky=cv2.resize(sky,(W,int(1376*W/768)),interpolation=cv2.INTER_CUBIC)[:H]
sky=np.clip((sky-sky.reshape(-1,3).mean(0))*1.15+np.float32([32,74,108]),0,255)
yy,xx=np.mgrid[0:H,0:W]; vig=1-0.25*(((xx-W/2)/W)**2+((yy-H/2)/H)**2)*2; sky=sky*vig[...,None]

SN=[(rng.uniform(0,W),rng.uniform(0,H),rng.uniform(50,130),rng.uniform(1.5,5),rng.uniform(0,6.28)) for _ in range(140)]
def snow(cv,t,op=1.0):
    m=np.zeros((H,W),np.float32)
    for x,y,v,r,ph in SN:
        yy_=(y+v*t)%(H+20)-10; xx_=x+18*math.sin(t*0.8+ph)
        cv2.circle(m,(int(xx_),int(yy_)),int(r),0.85,-1,cv2.LINE_AA)
    m=cv2.GaussianBlur(m,(0,0),1.2)*op; cv[:]=cv*(1-m[...,None])+255*m[...,None]

# подарки — бумажные наклейки
from gifts2 import GIFTS3 as GG
GB=[(rgba(b),rgba(l),(b.width/2,b.height-30.0)) for b,l in GG]
GFULL=[rgba(Image.alpha_composite(b,l)) for b,l in GG]
GX=[255,540,825]; GBASE=1180
def gift(cv,k,x,base,s=1,ang=0,op=1,ldx=0,ldy=0,lang=0,lop=1,shadow=0.5):
    body,lid,piv=GB[k]
    put_at(cv,body,x,base,s,ang,op,piv=piv,shadow=shadow)
    if lop*op>0: put_at(cv,lid,x+ldx,base+ldy,s,ang+lang,op*lop,piv=piv,shadow=shadow*0.6 if ldy==0 else 0)
BOX=load(ST+'box_sad.webp',h=760)
CARDS=[load(ST+'s/%02d.jpg'%n) for n in (19,27,13,10)]
def cover(spr,t,k0=1.0):
    r=spr[0]; s=max(W/r.shape[1],H/r.shape[0])*(1.0+0.04*t)
    im=cv2.resize(r,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC); y0=(im.shape[0]-H)//2; x0=(im.shape[1]-W)//2
    return im[y0:y0+H,x0:x0+W].copy()

# свеча (временная, нарисованная)
def make_candle():
    S=2; w,h=150*S,330*S; fh=150*S; im=Image.new('RGBA',(w+80*S,h+fh),(0,0,0,0)); d=ImageDraw.Draw(im)
    x0=40*S; y0=fh
    body=np.zeros((h,w,4),np.float32); xs=np.linspace(-1,1,w)
    shade=0.78+0.22*np.cos(xs*1.2)-0.10*np.clip(xs,0,1)
    col=np.float32([250,238,222]); body[...,:3]=col*shade[None,:,None]; body[...,3]=255
    body[:,:3]=body[:,:3]
    b=Image.fromarray(body.astype(np.uint8),'RGBA'); mk=Image.new('L',(w,h),0); ImageDraw.Draw(mk).rounded_rectangle((0,0,w-1,h-1),18*S,fill=255)
    ImageDraw.Draw(mk).ellipse((0,-14*S,w-1,14*S),fill=255); b.putalpha(mk); im.paste(b,(x0,y0),b)
    # воск сверху и подтёки
    d.ellipse((x0+4*S,y0-12*S,x0+w-4*S,y0+16*S),fill=(255,248,236,255))
    for dx,ln in ((22,60),(95,95),(128,40)):
        d.rounded_rectangle((x0+dx*S,y0,x0+dx*S+14*S,y0+ln*S),7*S,fill=(255,246,232,255))
    # фитиль
    d.line((x0+w//2,y0+2*S,x0+w//2,y0-22*S),fill=(50,35,30,255),width=4*S)
    # пламя со свечением
    gl=Image.new('RGBA',im.size,(0,0,0,0)); ImageDraw.Draw(gl).ellipse((x0+w//2-70*S,y0-150*S,x0+w//2+70*S,y0-0*S),fill=(255,200,90,150))
    gl=gl.filter(ImageFilter.GaussianBlur(28*S)); im=Image.alpha_composite(gl,im); d=ImageDraw.Draw(im)
    cx=x0+w//2; fy=y0-22*S
    pts=[(cx+30*S*math.sin(a)*(1-(1-math.cos(a))/2)**0.0*(0.5+0.5*math.cos(a/2)),fy-70*S*(1-math.cos(a))/2-0) for a in np.linspace(0,2*math.pi,60)]
    def flame(sc,colr):
        P_=[]
        for k in np.linspace(0,1,80):
            a=2*math.pi*k; yv=-math.cos(a)*0.5+0.5      # 0..1 снизу вверх
            r=math.sin(math.pi*yv)**0.8*(1-yv)**0.6*1.6
            P_.append((cx+math.copysign(r,math.sin(a))*26*S*sc,fy+8*S-yv*95*S*sc))
        d.polygon(P_,fill=colr)
    flame(1.0,(255,170,60,255)); flame(0.75,(255,222,120,255)); flame(0.45,(255,250,220,255))
    im=im.resize((im.width//S,im.height//S),Image.LANCZOS); return rgba(im)
CANDLE=make_candle()

# ---------- её видео и маска ----------
vid=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-i','r1.mov','-t',str(DUR+0.2),'-vf','format=rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
def mask(i):
    m=cv2.imread('mask/%05d.png'%min(i,1199),0); return cv2.resize(m,(W,H),interpolation=cv2.INTER_LINEAR).astype(np.float32)/255
def cutout(fr,m,s):
    rgb=cv2.resize(fr,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); a=cv2.resize(m,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
    ol=cv2.dilate((a>0.5).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11))).astype(np.float32)
    ol=cv2.GaussianBlur(ol,(0,0),1.0); return rgb,a,ol
def put_cut(cv,fr,m,s,x,y):
    rgb,a,ol=cutout(fr,m,s)
    sh=cv2.GaussianBlur(ol,(0,0),12)*0.45; paste(cv,np.zeros_like(rgb)+np.float32([8,10,30]),sh,x+8,y+14)
    paste(cv,np.full_like(rgb,255),ol,x,y); paste(cv,rgb,a,x,y)

# ---------- запись экрана в телефоне ----------
SCR=P+'vid16/ScreenRecording_12-16-2026 13-51-43_1.MP4'
SW=520; SH=int(SW*2532/1170); BZ=22; PW,PH=SW+2*BZ,SH+2*BZ; PX,PY=(W-PW)//2+80,300
SEGS=[(21.14,23.0,45.0,46.6),(23.0,28.38,48.0,52.4),(28.38,30.70,178.4,180.9),(30.70,32.66,149.5,154.5),(32.66,34.62,591.0,594.6)]
ph=Image.new('RGBA',(PW,PH),(0,0,0,0)); d=ImageDraw.Draw(ph)
d.rounded_rectangle((0,0,PW-1,PH-1),70,fill=(28,28,30,255)); d.rounded_rectangle((3,3,PW-4,PH-4),67,outline=(110,110,118,255),width=3)
PHONE=rgba(ph); scm=Image.new('L',(SW,SH),0); ImageDraw.Draw(scm).rounded_rectangle((0,0,SW-1,SH-1),48,fill=255); SCM=np.asarray(scm).astype(np.float32)/255
psh=cv2.GaussianBlur(PHONE[1],(0,0),16)*0.55
cur=[None,None,None]
def scr_frame(t):
    for k,(a,b,s0,s1) in enumerate(SEGS):
        if a<=t<b:
            if cur[0]!=k:
                if cur[1]: cur[1].kill()
                f=(b-a)/(s1-s0)
                cur[:]=[k,subprocess.Popen(['ffmpeg','-nostdin','-v','error','-ss',str(s0),'-t',str(s1-s0+0.5),'-i',SCR,'-vf',f'setpts=(PTS-STARTPTS)*{f},fps={FPS},scale={SW}:{SH}:flags=lanczos,format=rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE),None]
            raw=cur[1].stdout.read(SW*SH*3)
            if len(raw)==SW*SH*3: cur[2]=np.frombuffer(raw,np.uint8).reshape(SH,SW,3).astype(np.float32)
            return cur[2]
    return cur[2]

# ---------- надписи ----------
def pop(cv,spr,cx,cy,t,t0,side=1,t1=None):
    if t<t0 or (t1 and t>=t1): return
    u=t-t0; k=min(u/0.22,1); e=1-(1-k)**3
    sc=1+0.12*math.sin(min(u/0.3,1)*math.pi)*(1-k*0.5)
    dx=side*(1-e)*260; op=min(1,u/0.08)
    if t1 and t1-t<0.12: op*=max(0,(t1-t)/0.12)
    put_at(cv,spr,cx+dx,cy,sc,0,op)

SUBS=json.load(open('r1.json'))
words=[w for s in SUBS['segments'] for w in s['words'] if w['start']<DUR]
FIX={'подруги':'подруге','да':'до','смотри':'смотри','как':'плюс'}
chunks=[]; buf=[]
def wclean(w):
    s=w['word'].strip().lower().strip('.,!'); return FIX.get(s,s)
SMALL={'в','и','на','по','что','до','от','тем','как','я','но','эта','она','все','так','для','без','это','кто'}
i=0
while i<len(words):
    c=[words[i]]
    if wclean(words[i]) in SMALL and i+1<len(words): c.append(words[i+1]); i+=1
    elif i+1<len(words) and words[i]['word'].strip()[-1] not in '.,?!' and wclean(words[i+1]) not in SMALL and len(wclean(words[i]))+len(wclean(words[i+1]))<=12 and words[i+1]['start']-words[i]['end']<0.25: c.append(words[i+1]); i+=1
    chunks.append((c[0]['start'],c[-1]['end'],' '.join(wclean(w) for w in c))); i+=1
# «до смотри» -> «досмотри»
chunks=[(a,b,s.replace('до смотри','досмотри')) for a,b,s in chunks]
SUBSPR={}
def sub(cv,t,cx=W/2,mw=720):
    for k,(a,b,s) in enumerate(chunks):
        nb=chunks[k+1][0] if k+1<len(chunks) else b+0.4
        if a-0.03<=t<min(nb,b+0.5):
            if (s,mw) not in SUBSPR: SUBSPR[(s,mw)]=text_spr(s,42,sh=0.85,maxw=mw)
            spr=SUBSPR[(s,mw)]; u=t-a+0.03; sc=0.92+0.08*min(1,u/0.1)
            put_at(cv,spr,cx,1585,sc); return

T=lambda s,sz=60,fill=PINK,st=3: text_spr(s,sz,fill,st,WHITE,maxw=620 if s in ('по цене свечки','реально стоящее') else 760)
TX={k:T(k) for k in ['по цене свечки','реально стоящее','покопаться в себе','визуальное искусство','психотерапия','вариант 1','работает онлайн','в закрытую','в открытую','все расклады','сохраняются','первая неделя','бесплатно','всего 15 $']}
TX['что же это?']=text_spr('что же это?',70,WHITE,0,sh=0.9)
QM=text_spr('?',110,PINK,4,WHITE)
# заголовок как в ролике «Мой папа кришнаит»: Inter Black, розовый, тень из точек
TPINK=np.float32([232,144,171]); TDARK=np.float32([194,102,138]); INTER='/usr/share/fonts/opentype/inter/Inter-Black.otf'
def _dots():
    d=Image.new('L',(W,H),0); dd=ImageDraw.Draw(d)
    for y in range(0,H,16):
        for x in range((y//16%2)*8,W,16): dd.ellipse([x-5,y-5,x+5,y+5],fill=255)
    return np.asarray(d,dtype=np.float32)/255
def _glyph(d,t,cx,cy,bw,bh):
    fs=400
    while True:
        f=ImageFont.truetype(INTER,fs); b=d.textbbox((0,0),t,font=f)
        if (b[2]-b[0]<=bw and b[3]-b[1]<=bh) or fs<40: break
        fs-=6
    d.text((cx-(b[2]-b[0])/2-b[0],cy-(b[3]-b[1])/2-b[1]),t,font=f,fill=255)
_L=Image.new('L',(W,H),0); _d=ImageDraw.Draw(_L)
for k,tl in enumerate(('ЧТО ПОДАРИТЬ','ПОДРУГЕ?')): _glyph(_d,tl,540,505+k*175,820,150)
_sh=_L.transform(_L.size,Image.AFFINE,(1,0,-24,0,1,-24)).filter(ImageFilter.MaxFilter(9))
TA=np.asarray(_L,dtype=np.float32)/255; TS=np.asarray(_sh,dtype=np.float32)/255*_dots()
def _tf(a,sc,dy,cx=540,cy=590):
    M=np.float32([[sc,0,cx-cx*sc],[0,sc,cy+dy-cy*sc]]); return cv2.warpAffine(a,M,(W,H),flags=cv2.INTER_LINEAR)
def title(cv,t,fg):
    p=min(1,t/0.25); e=1-(1-p)**3; sc=0.76*(0.8+0.2*e+0.06*math.sin(p*math.pi)); dy=210-590   # всё время над головой
    k=min(1,t/0.08)
    A=_tf(TA,sc,dy); S=_tf(TS,sc,dy)*(1-A)
    for a,c in ((S*k,TDARK),(A*k,TPINK)): cv[:]=cv*(1-a[...,None])+c*a[...,None]

# ---------- звуки ----------
SR=44100; SFX=np.zeros((int((DUR+3)*SR),2),np.float32)
def add(t,x,g=1.0):
    i=int(t*SR)
    if i>=len(SFX): return
    x=x[:len(SFX)-i]; SFX[i:i+len(x)]+=(x[:,None] if x.ndim==1 else x)*g
def env(n,dec): return np.exp(-np.arange(n)/SR*dec)
def pam(f=740):
    n=int(0.35*SR); tt=np.arange(n)/SR
    x=np.sin(2*np.pi*f*tt)*env(n,14)+0.35*np.sin(2*np.pi*f*2.01*tt)*env(n,30)+0.15*np.sin(2*np.pi*f*3.98*tt)*env(n,50)
    x[:int(0.004*SR)]*=np.linspace(0,1,int(0.004*SR)); return x*0.22
def bell(f=1318):
    n=int(1.6*SR); tt=np.arange(n)/SR; x=sum(a*np.sin(2*np.pi*f*r*tt)*env(n,d) for r,a,d in ((1,1,3),(2.76,0.5,6),(5.4,0.25,10),(8.9,0.1,16)))
    x[:200]*=np.linspace(0,1,200); return x*0.13
def scribble(d=0.45):
    n=int(d*SR); x=rng.standard_normal(n).astype(np.float32); x=np.convolve(x,np.ones(6)/6,'same')-np.convolve(x,np.ones(40)/40,'same')
    am=0.5+0.5*np.abs(np.sin(np.arange(n)/SR*2*np.pi*7)); return x*am*np.hanning(n)*0.5
def shimmer(d=1.6):
    n=int(d*SR); x=np.zeros(n)
    for k in range(18):
        st=int(rng.uniform(0,d-0.3)*SR); f=rng.uniform(2200,4200); m=int(0.3*SR); tt=np.arange(m)/SR
        x[st:st+m]+=np.sin(2*np.pi*f*tt)*np.exp(-tt*18)*rng.uniform(0.3,1)
    return x*0.05
import wave
def readwav(fn):
    raw=subprocess.run(['ffmpeg','-v','error','-i',fn,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.float32).reshape(-1,2)
WH=readwav('whoosh_papa.wav'); WH=WH/np.abs(WH).max()*10**(-28/20)   # «вжух» из ролика про папу, −28 дБ
CUTS=[5.98,10.92,15.38,17.42,21.14,34.62]
EV=CUTS+[15.88,0.0,3.24,3.84,5.14,6.06,6.44,6.88,7.48,10.14,11.84,12.70,14.18,18.35,19.28,20.21,27.30,28.9,30.72,32.96,33.94,35.24,36.22,37.88]
for t0 in EV: add(max(0,t0-0.28),WH)

# ---------- кадры ----------
enc=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
     '-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','v_'+OUT],stdin=subprocess.PIPE)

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

STRK=None
FALL=[(200,-250,25,0,0.85),(880,-700,-25,1,0.75),(560,-1250,15,2,0.85),(330,-950,0,3,1),(760,-200,0,3,0.8),(140,-1500,0,3,0.9),(950,-1350,0,3,0.8)]
SHT=load(P+'vid16/clip/paper/shtory_ns4.png',w=W)
for fi in range(N):
    t=fi/FPS
    raw=vid.stdout.read(W*H*3)
    if len(raw)<W*H*3: break
    fr=np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(np.float32); m=mask(fi)
    if t<5.98:
        cv=fr.copy()
        if t<2.94:
            if HOOK=='B':  # шторы раскрываются, она на нарисованном небе
                cv=sky.copy(); snow(cv,t); paste(cv,fr,m,0,0)
                p=min(1,t/0.7); e=1-(1-p)**3; off=int((1-e)*330)
                sr_,sa_=SHT[0][:H],SHT[1][:H]; tmp=np.zeros((H,W,3),np.float32); ta=np.zeros((H,W),np.float32)
                tmp[:,:W//2-off]=sr_[:,off:W//2]; ta[:,:W//2-off]=sa_[:,off:W//2]
                tmp[:,W//2+off:]=sr_[:,W//2:W-off]; ta[:,W//2+off:]=sa_[:,W//2:W-off]
                tmp[:330],ta[:330]=sr_[:330],sa_[:330]
                sh=cv2.GaussianBlur(ta,(0,0),12)*0.5; cv[:]=cv*(1-sh[...,None])+np.float32([4,8,16])*sh[...,None]
                cv[:]=cv*(1-ta[...,None])+tmp*ta[...,None]
            if HOOK=='C':  # подарки и вопросы падают позади неё
                for k,(x,y0,vx,kind,s) in enumerate(FALL):
                    y=y0+350*t+260*t*t; ang=vx*t*3
                    if kind<3: put_at(cv,GFULL[kind],x+vx*t,y,s*1.3,ang,shadow=0.4)
                    else: put_at(cv,QM,x,y,s,ang)
                paste(cv,fr,m,0,0)
            if HOOK in 'AC': snow(cv,t,0.8)
            title(cv,t,m)
        else:
            # свеча качается как колокольчик
            if t>=3.24:
                u=t-3.24; s=min(1,u/0.18); s=1-(1-s)**2
                ang=22*math.sin(2*math.pi*1.4*u)*math.exp(-0.7*u)
                ch,cw=CANDLE[1].shape; piv=(cw/2,-120)
                r,a,c=xform(CANDLE[0],CANDLE[1],s*1.3,ang,(cw/2,-90.0))
                # опора над свечой — в точке (190,170)
                paste(cv,r,a,245-c,200-c)
                if t>=4.86:
                    q1=min(1,(t-4.86)/0.25); q2=min(1,max(0,(t-5.20)/0.22))
                    ov=np.zeros((H,W),np.float32)
                    x0,y0_,x1,y1_=110,420,400,900
                    cv2.line(ov,(x0,y0_),(int(x0+(x1-x0)*q1),int(y0_+(y1_-y0_)*q1)),1.0,26,cv2.LINE_AA)
                    if q2>0: cv2.line(ov,(x1,y0_),(int(x1+(x0-x1)*q2),int(y0_+(y1_-y0_)*q2)),1.0,26,cv2.LINE_AA)
                    ov=cv2.GaussianBlur(ov,(0,0),1.5); cv[:]=cv*(1-ov[...,None])+np.float32([220,30,50])*ov[...,None]
            pop(cv,TX['по цене свечки'],W/2+70,250,t,3.84,1,5.14)
            pop(cv,TX['реально стоящее'],W/2+70,250,t,5.14,-1)
    elif t<10.92:   # три подарка на синем фоне, «что же это?», она в углу
        cv=sky.copy(); snow(cv,t)
        e=1-(1-min(1,(t-9.94)/0.4))**3 if t>=9.94 else 0
        for k in (0,1,2):
            t0=(6.06,6.44,6.88)[k]
            if t<t0: continue
            u=t-t0; sc=min(1,u/0.2); sc=(1-(1-sc)**3)*(1+0.15*math.sin(min(u/0.35,1)*math.pi))
            x,base=GX[k],GBASE+6*math.sin(t*2.5+k*2); op=1; ang=2*math.sin(t*3+k)
            if k==0 and e>0:
                x=x+(W/2-x)*e; base=base+(1250-base)*e; sc*=1+0.35*e; ang=7*math.sin((t-9.94)*28)*(t>10.3)
            elif e>0: op=1-e; base+=e*600
            if op>0: gift(cv,k,x,base,sc,ang,op)
        if t<9.94: pop(cv,TX['что же это?'],W/2,300,t,7.48)
        else: pop(cv,TX['вариант 1'],W/2,300,t,10.14)
        put_cut(cv,fr,m,0.40,W-430,H-int(H*0.40)+10)
    elif t<15.38:   # она, розовые качества
        cv=fr.copy()
        pop(cv,TX['покопаться в себе'],W/2,170,t,11.84,-1); pop(cv,TX['визуальное искусство'],W/2,255,t,12.70,1); pop(cv,TX['психотерапия'],W/2,340,t,14.18,-1)
    elif t<17.42:   # колода выходит из подарка, искорки
        cv=sky.copy(); snow(cv,t)
        u=t-15.38
        # подарок вздрагивает, вспыхивает мягкий свет, на его месте — колода (как подарок в боте)
        bo=1-min(1,max(0,(u-0.5)/0.25))
        k=min(1,max(0,(u-0.5)/0.55)); e=1-(1-k)**3; by_=1080-330*e*1.2
        if bo>0:
            sh=6*math.sin(u*55)*(u<0.5); gs=1.3*(1+0.06*max(0,u-0.4)/0.35)
            gift(cv,0,W/2+sh*2,1250,gs,sh,bo,lop=0)
        if u>=0.5: put_at(cv,BOX,W/2,by_,0.45+0.55*e,0,min(1,(u-0.5)/0.15),shadow=0.5)
        if u>=0.5: sparkles(cv,t,W/2,by_,300,420,15.9 if t<17.2 else 99)
        fl=max(0,1-abs(u-0.55)/0.2)
        if fl>0:
            g=np.exp(-(((xx-W/2)/380)**2+((yy-1000)/480)**2))*fl*0.75; cv[:]=cv+(255-cv)*g[...,None]
    elif t<21.14:   # карты на весь экран, она в углу
        idx=min(3,int((t-17.42)/0.93)); tl=t-17.42-idx*0.93
        cv=cover(CARDS[idx],tl)
        if tl<0.12 and idx>0:
            prev=cover(CARDS[idx-1],0.93); a=tl/0.12; sh=int((1-a)*0)
            cv=prev*(1-a)+cv*a
        put_cut(cv,fr,m,0.42,W-430,H-int(H*0.42)+10)
    elif t<34.62:   # телефон с записью экрана
        cv=sky.copy(); snow(cv,t)
        u=t-21.14; e=1-(1-min(1,u/0.35))**3; dy=(1-e)*900
        sc=scr_frame(t)
        paste(cv,np.zeros((PH,PW,3),np.float32)+np.float32([6,10,24]),psh,PX+10,PY+dy+22)
        paste(cv,*PHONE,PX,PY+dy)
        if sc is not None: paste(cv,sc,SCM,PX+BZ,PY+BZ+dy)
        lab=[('работает онлайн',27.30,28.9,150),('в закрытую',28.9,30.72,150),('в открытую',30.72,32.68,150),('все расклады',32.96,34.62,130),('сохраняются',33.94,34.62,235)]
        for s,a,b,y in lab: pop(cv,TX[s],W/2,y,t,a,1 if y!=215 else -1,b)
        put_cut(cv,fr,m,0.40,40,H-int(H*0.40)+10)
    else:
        cv=fr.copy()
        pop(cv,TX['первая неделя'],W/2,170,t,35.24,-1); pop(cv,TX['бесплатно'],W/2,255,t,36.22,1); pop(cv,TX['всего 15 $'],W/2,340,t,37.88,-1)
    # толчок при смене сцены
    for c in CUTS:
        if c<=t<c+0.25:
            k=1.05-0.05*(t-c)/0.25; z=cv2.resize(cv,None,fx=k,fy=k,interpolation=cv2.INTER_LINEAR); y0=(z.shape[0]-H)//2; x0=(z.shape[1]-W)//2; cv=z[y0:y0+H,x0:x0+W]
    if 5.98<=t<10.92 or 17.42<=t<21.14: sub(cv,t,W/2-110,560)
    elif 21.14<=t<34.62: sub(cv,t,W/2+130,560)
    elif not (t<2.94): sub(cv,t)
    enc.stdin.write(np.clip(cv,0,255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait()
# звук: её голос + эффекты
voice=readwav('r1.mov')[:int(DUR*SR)]; L=len(voice); mix=voice+SFX[:L]
mix=np.clip(mix,-1,1).astype(np.float32); mix.tofile('a_'+OUT+'.f32')
subprocess.run(['ffmpeg','-v','error','-y','-i','v_'+OUT,'-f','f32le','-ar',str(SR),'-ac','2','-i','a_'+OUT+'.f32','-c:v','copy','-c:a','aac','-b:a','192k','-shortest',OUT])
print('ok',OUT)
