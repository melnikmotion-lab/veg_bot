# фигуры за спиной Лилы (как у auuro.ra.a): розовые знаки между стеной и человеком
import numpy as np,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
import mediapipe as mp
from mediapipe.tasks.python import vision,BaseOptions
PINK=(232,144,171); DARK=(194,102,138)
INTER='/usr/share/fonts/opentype/inter/Inter-Black.otf'; DJ='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
SH=[(0.0,3.3,'title'),(4.85,6.7,'12'),(7.8,9.9,'$'),(11.6,14.9,'?'),(23.2,27.9,'!'),
    (29.85,31.1,'19'),(31.3,33.4,'54'),(34.3,38.0,'✕'),(56.0,60.6,'★'),(61.7,64.3,'♥')]
W,H=1080,1920
def build(kind):
    L=Image.new('L',(W,H),0); d=ImageDraw.Draw(L)
    if kind=='title':
        f=ImageFont.truetype(INTER,168)
        for k,t in enumerate(['МОЙ ПАПА','КРИШНАИТ']):
            bb=d.textbbox((0,0),t,font=f); d.text(((W-(bb[2]-bb[0]))/2-bb[0],420+k*175-bb[1]),t,font=f,fill=255)
    else:
        sym=kind in ('✕','★','♥')
        f=ImageFont.truetype(DJ if sym else INTER,1000 if sym else 820)
        bb=d.textbbox((0,0),kind,font=f); w,h=bb[2]-bb[0],bb[3]-bb[1]
        if w>1000:
            f=ImageFont.truetype(DJ if sym else INTER,int((1000 if sym else 820)*1000/w)); bb=d.textbbox((0,0),kind,font=f); w,h=bb[2]-bb[0],bb[3]-bb[1]
        d.text(((W-w)/2-bb[0],700-h/2-bb[1]),kind,font=f,fill=255)
    # растровые точки (как у образца): сетка кружков в тёмно-розовом, со сдвигом
    dots=Image.new('L',(W,H),0); dd=ImageDraw.Draw(dots)
    for y in range(0,H,16):
        for x in range((y//16%2)*8,W,16): dd.ellipse([x-5,y-5,x+5,y+5],fill=255)
    sh=ImageChops.offset(L,26,26).filter(ImageFilter.MaxFilter(9))
    dm=ImageChops.multiply(sh,dots)
    return L,dm
cache={}
seg=vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path='models/seg.tflite'),output_confidence_masks=True))
prev=[None]
def fgmask(arr):
    r=seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.ascontiguousarray(arr)))
    m=1-r.confidence_masks[0].numpy_view()[...,0]
    if prev[0] is not None: m=np.maximum(m,0.0)*0.7+prev[0]*0.3
    prev[0]=m
    # субтитры сверху тоже оставляем впереди
    top=arr[:420].mean(2)>200; m=m.copy(); m[:420][top]=1
    return Image.fromarray((np.clip(m,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5))
def ease_back(p,s=1.5): p-=1; return p*p*((s+1)*p+s)+1
def scaled(L,sc,dy):
    if abs(sc-1)<1e-3 and dy==0: return L
    w,h=int(W*sc),int(H*sc); im=L.resize((w,h),Image.BILINEAR)
    out=Image.new('L',(W,H),0); cy=700
    out.paste(im,(int((W-w)/2),int(cy-cy*sc+dy))); return out
def behind(img,n,ev):
    t=n/30; act=[s for s in SH if s[0]-0.01<=t<s[1]+0.2]
    if not act: prev[0]=None; return
    arr=np.asarray(img); fg=fgmask(arr)
    # картинки Лилы на кадре тоже впереди
    for e in ev:
        if e['i']<=n<e['end']: fg.paste(255,tuple(e['box']))
    fga=np.asarray(fg,dtype=np.float32)/255
    for s0,s1,k in act:
        # сначала знак виден целиком поверх Лилы, потом она «выходит» вперёд
        F=36 if k=='title' else 20; m=min(1,max(0,(n-s0*30-F)/6))
        inv=Image.fromarray((255*(1-fga*m)).astype(np.uint8))
        if k not in cache: cache[k]=build(k)
        L,Dm=cache[k]; fi=(n-s0*30)
        p=min(1,fi/8); sc=0.82+0.18*ease_back(p) if p<1 else 1
        al=min(1,fi/4)*max(0,min(1,(s1*30+6-n)/6))
        dy=-12*(t-s0)
        pd=min(1,max(0,(fi-3)/8)); scd=0.82+0.18*ease_back(pd) if pd<1 else 1
        for lay,col,ss,a2 in ((Dm,DARK,scd,al*min(1,max(0,(fi-3)/4))),(L,PINK,sc,al)):
            if a2<=0: continue
            A=scaled(lay,ss,dy); A=ImageChops.multiply(A,inv)
            if a2<1: A=A.point(lambda v:int(v*a2))
            img.paste(col,(0,0),A)
