# знаки за спиной Лилы (версия 1 + правки Лилы 7.12)
import numpy as np,math,random
from PIL import Image,ImageDraw,ImageFont,ImageFilter
import mediapipe as mp
from mediapipe.tasks.python import vision,BaseOptions
PINK=(232,144,171); DARK=(194,102,138); W,H=1080,1920
INTER='/usr/share/fonts/opentype/inter/Inter-Black.otf'; DJ='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
# (начало, конец, вид, содержимое)
SH=[(0.0,3.4,'title',None),(4.7,7.6,'pair',('1','2')),(8.0,10.6,'pair',('2','$')),(11.6,14.9,'qs',None),
    (23.6,27.9,'three',('!','!','!')),(29.7,31.2,'pair',('1','9')),(31.3,33.4,'one','54'),
    (33.6,38.0,'cross','✕'),(57.6,61.0,'shine',None),(63.2,64.4,'words',('ЛУЧШИЙ','ДРУГ'))]
def dots():
    d=Image.new('L',(W,H),0); dd=ImageDraw.Draw(d)
    for y in range(0,H,16):
        for x in range((y//16%2)*8,W,16): dd.ellipse([x-5,y-5,x+5,y+5],fill=255)
    return np.asarray(d,dtype=np.float32)/255
DOTS=dots()
def glyph(d,t,cx,cy,bw,bh,font=INTER):
    fs=1000
    while True:
        f=ImageFont.truetype(font,fs); b=d.textbbox((0,0),t,font=f)
        if (b[2]-b[0]<=bw and b[3]-b[1]<=bh) or fs<40: break
        fs-=10
    d.text((cx-(b[2]-b[0])/2-b[0],cy-(b[3]-b[1])/2-b[1]),t,font=f,fill=255)
def fs_for(t,bw,bh,font=INTER):
    d=ImageDraw.Draw(Image.new('L',(10,10))); fs=1000
    while True:
        f=ImageFont.truetype(font,fs); b=d.textbbox((0,0),t,font=f)
        if (b[2]-b[0]<=bw and b[3]-b[1]<=bh) or fs<40: return fs
        fs-=10
FS54=fs_for('54',1000,820)  # все цифры и знаки — размером как «54»
BASE=None
def at(d,t,x,side):  # side: -1 левый край у x, 0 центр в x, 1 правый край у x; одна линия букв, как у «54»
    f=ImageFont.truetype(INTER,FS54); b=d.textbbox((0,0),t,font=f); w=b[2]-b[0]
    r=d.textbbox((0,0),'54',font=f); y=700-(r[3]-r[1])/2-r[1]
    left={-1:x,0:x-w/2,1:x-w}[side]
    d.text((left-b[0],y),t,font=f,fill=255)
def layer(fn):
    L=Image.new('L',(W,H),0); fn(ImageDraw.Draw(L)); return L
def with_shadow(L,o=24):
    sh=L.transform(L.size,Image.AFFINE,(1,0,-o,0,1,-o)).filter(ImageFilter.MaxFilter(9))
    a=np.asarray(L,dtype=np.float32)/255; s=np.asarray(sh,dtype=np.float32)/255*DOTS
    return a,s
def tf(a,sc=1,dx=0,dy=0,cx=540,cy=700):
    if sc==1 and dx==0 and dy==0: return a
    im=Image.fromarray((a*255).astype(np.uint8))
    im=im.transform((W,H),Image.AFFINE,(1/sc,0,cx-(cx+dx)/sc,0,1/sc,cy-(cy+dy)/sc),Image.BILINEAR)
    return np.asarray(im,dtype=np.float32)/255
cache={}
def build(kind,c):
    if kind=='title':
        return [with_shadow(layer(lambda d:[glyph(d,t,540,505+k*175,1000,165) for k,t in enumerate(('МОЙ ПАПА','КРИШНАИТ'))]))]
    if kind=='words':  # как заголовок, за Лилой
        return [with_shadow(layer(lambda d:[glyph(d,t,540,505+k*175,1000,165) for k,t in enumerate(c)]))]
    if kind=='pair':
        return [with_shadow(layer(lambda d:at(d,c[0],40,-1))),with_shadow(layer(lambda d:at(d,c[1],1040,1)))]  # «5   4»
    if kind=='three':
        return [with_shadow(layer(lambda d:at(d,c[0],60,-1))),with_shadow(layer(lambda d:at(d,c[1],540,0))),with_shadow(layer(lambda d:at(d,c[2],1020,1)))]
    if kind in ('one','cross'):
        if c=='?': return [with_shadow(layer(lambda d:at(d,c,540,0)))]
        return [with_shadow(layer(lambda d:glyph(d,c,540,700,1000,820,DJ if c=='✕' else INTER)))]
seg=vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path='models/seg.tflite'),output_confidence_masks=True))
prev=[None]
def fgmask(arr):
    m=1-seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.ascontiguousarray(arr))).confidence_masks[0].numpy_view()[...,0]
    if prev[0] is not None: m=m*0.7+prev[0]*0.3
    prev[0]=m; m=np.clip((m-0.2)/0.6,0,1); top=arr[:420].mean(2)>200; m[:420][top]=1
    return np.asarray(Image.fromarray((np.clip(m,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)),dtype=np.float32)/255
def ease_back(p,s=1.6): p-=1; return p*p*((s+1)*p+s)+1
def star(d,x,y,r,v):
    q=r*0.28; d.polygon([(x,y-r),(x+q,y-q),(x+r,y),(x+q,y+q),(x,y+r),(x-q,y+q),(x-r,y),(x-q,y-q)],fill=v)
random.seed(7); SPK=[(random.uniform(0,2*math.pi),random.uniform(0,1.6),random.uniform(14,34)) for _ in range(60)]
def shine(fi):  # сияшки расходятся от Лилы
    L=Image.new('L',(W,H),0); d=ImageDraw.Draw(L)
    for ang,ph,r in SPK:
        k=((fi/30)*0.55+ph/1.6)%1
        dist=120+700*k; x=540+math.cos(ang)*dist*0.8; y=820+math.sin(ang)*dist
        v=int(255*min(1,k*4)*min(1,(1-k)*3)); s=r*(0.6+0.6*abs(math.sin(fi/5+ph*4)))
        if v>0: star(d,x,y,s,v)
    return np.asarray(L,dtype=np.float32)/255
random.seed(11); QS=[(random.uniform(0,2*math.pi),random.uniform(0,1.6),random.uniform(70,150),random.uniform(-25,25)) for _ in range(34)]
QSPR={}
QBAND=np.ones((H,1),np.float32); QBAND[180:440]=0; QBAND[140:180,0]=np.linspace(1,0,40); QBAND[440:480,0]=np.linspace(0,1,40)  # не заходить на субтитры
def qsprite(sz,rot):
    k=(int(sz),int(rot))
    if k not in QSPR:
        f=ImageFont.truetype(INTER,int(sz)); L=Image.new('L',(int(sz*1.6),int(sz*1.6)),0); d=ImageDraw.Draw(L)
        d.text((L.width/2,L.height/2),'?',font=f,fill=255,anchor='mm'); QSPR[k]=L.rotate(rot,Image.BICUBIC)
    return QSPR[k]
def qmarks(fi):  # розовые вопросики разлетаются от Лилы, как сияшки
    A=Image.new('L',(W,H),0); S=Image.new('L',(W,H),0)
    for ang,ph,sz,rot in QS:
        k=((fi/30)*0.45+ph/1.6)%1
        dist=150+750*k; x=540+math.cos(ang)*dist*0.8; y=820+math.sin(ang)*dist
        v=min(1,k*4)*min(1,(1-k)*3)
        if v<=0: continue
        sp=qsprite(sz*(0.7+0.5*k),rot+fi*0.8*(1 if ang>math.pi else -1)).point(lambda p:int(p*v))
        A.paste(sp,(int(x-sp.width/2),int(y-sp.height/2)),sp)
        S.paste(sp,(int(x-sp.width/2+7),int(y-sp.height/2+7)),sp)
    return np.asarray(A,dtype=np.float32)/255*QBAND,np.asarray(S,dtype=np.float32)/255*QBAND
def paint(out,a,col):
    out*= (1-a[...,None]); out+=a[...,None]*np.array(col,np.float32)
def behind(img,n,ev):
    t=n/30; act=[s for s in SH if s[0]<=t<s[1]+0.2]
    if not act: prev[0]=None; return
    arr=np.asarray(img); fg=fgmask(arr)
    for e in ev:
        if e['i']<=n<e['end']: x0,y0,x1,y1=e['box']; fg[y0:y1,x0:x1]=1
    out=arr.astype(np.float32)
    for s0,s1,kind,c in act:
        fi=n-s0*30; al=min(1,fi/3)*max(0,min(1,(s1*30+6-n)/6))
        if kind=='shine':
            a=shine(fi)*al*(1-fg); paint(out,a,(255,255,255)); continue
        if kind=='qs':
            A,S=qmarks(fi); paint(out,S*al*(1-fg),DARK); paint(out,A*al*(1-fg),PINK); continue
        key=(kind,c)
        if key not in cache: cache[key]=build(kind,c)
        for j,(A,S) in enumerate(cache[key]):
            m=1
            if kind=='title':   # сначала над Лилой, потом опускается за неё
                p=min(1,max(0,(fi-36)/12)); e=1-(1-p)**3
                sc,dy=0.6+0.4*e,(150-590)*(1-e); cx,cy=540,590; dx=0; m=0 if p==0 else 1
            elif kind in ('pair','three'):
                fj=max(0,fi-4*j); p=min(1,fj/8); sc=0.8+0.2*ease_back(p); dx=0; dy=0
                cx,cy=((250,830) if kind=='pair' else (160,540,920))[j],700
                if fj==0 and j: continue
            elif kind=='cross':  # крестик выплывает слева и уходит вправо
                p=fi/((s1-s0)*30); dx=int(-1100+2200*p); sc=1; dy=0; cx,cy=540,700; al2=1
            else:
                p=min(1,fi/8); sc=0.82+0.18*ease_back(p); dx=0; dy=0; cx,cy=540,700
            k=al*(1-fg*m)
            Aa=tf(A,sc,dx,dy,cx,cy); paint(out,tf(S,sc,dx,dy,cx,cy)*(1-Aa)*k,DARK); paint(out,Aa*k,PINK)
    img.paste(Image.fromarray(np.clip(out,0,255).astype(np.uint8)))
