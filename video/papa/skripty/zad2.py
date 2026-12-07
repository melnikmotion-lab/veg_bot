# слова по обе стороны от Лилы (за её спиной, но рядом — чтобы читалось)
import numpy as np,json
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageChops
import mediapipe as mp
from mediapipe.tasks.python import vision,BaseOptions
PINK=(232,144,171); DARK=(194,102,138); W,H=1080,1920
INTER='/usr/share/fonts/opentype/inter/Inter-Black.otf'
words=json.load(open('papa/words.json'))
def at(key,after=0):
    for s,e,x in words:
        if s>=after-0.05 and key in x.lower(): return s
    raise Exception(key)
R='МОЙ\nПАПА','КРИШ-\nНАИТ'
P=[ # (якорное слово, после секунды, левое, правое)
 ('бедные',2,'БЕД-\nНЫЕ','?'),('когда',4,'12','ЛЕТ'),('тысячи',7,'2000','$'),('цены',10,'ЦЕНЫ','?'),('покупала',16,'ВСЁ,\nЧТО','ХОЧУ'),
 ('пожертвований',19,'ПОЖЕР-\nТВОВА-\nНИЯ','?'),('нет',22,'НЕТ','!'),('инженером',23.5,'ИНЖЕ-\nНЕР','СУТ-\nКАМИ'),
 ('19',29,'В 19','ЛЕТ'),('54',31,'СЕЙЧАС','54'),('мясо',33.5,'НЕ ЕЛ','МЯСО'),('алкоголь',35,'НЕ ПИЛ','АЛКО-\nГОЛЬ'),
 ('мясо',38,'БЕЗ','МЯСА\nРЫБЫ\nЯИЦ'),('утробе',41,'ДАЖЕ','В УТ-\nРОБЕ'),('папа',44,*R),
 ('связи',49,'СВЯЗИ','ВЕЗДЕ'),('связи',52.3,'СВЯЗИ','У МАМЫ'),('папа',53.7,*R),('счастливой',55,'СЧАСТ-\nЛИВАЯ','СЕМЬЯ'),
 ('мечты',59,'МЕЧТЫ','МАМЫ'),('папа',61.5,*R),('лучший',62.5,'ЛУЧШИЙ','ДРУГ')]
SH=[(0.0,2.6,*R)]
st=[max(at(k,a)-0.15,0) for k,a,_,_ in P]
for i,(k,a,l,r) in enumerate(P):
    end=st[i+1]-0.05 if i+1<len(P) else 64.3
    SH.append((st[i],min(end,st[i]+3.6),l,r))
def dots():
    d=Image.new('L',(W,H),0); dd=ImageDraw.Draw(d)
    for y in range(0,H,16):
        for x in range((y//16%2)*8,W,16): dd.ellipse([x-5,y-5,x+5,y+5],fill=255)
    return d
DOTS=dots()
def block(d,txt,cx,cy,bw,bh):
    lines=txt.split('\n'); fs=330
    while fs>40:
        f=ImageFont.truetype(INTER,fs); bbs=[d.textbbox((0,0),t,font=f) for t in lines]
        lh=fs*0.95; tw=max(b[2]-b[0] for b in bbs); th=lh*len(lines)
        if tw<=bw and th<=bh: break
        fs-=6
    y=cy-th/2
    for t,b in zip(lines,bbs):
        d.text((cx-(b[2]-b[0])/2-b[0],y-b[1]+(lh-(b[3]-b[1]))/2),t,font=f,fill=255); y+=lh
def build(l,r):
    out=[]
    for side,txt in (('L',l),('R',r)) if l!='title' else (('T',None),):
        L=Image.new('L',(W,H),0); d=ImageDraw.Draw(L)
        if side=='T':
            for k,t in enumerate(R): block(d,t,540,510+k*175,1000,170)
        else: block(d,txt,128 if side=='L' else 955,610,225,330)
        sh=ImageChops.offset(L,14,14).filter(ImageFilter.MaxFilter(5))
        out.append((side,L,ImageChops.multiply(sh,DOTS)))
    return out
cache={}
seg=vision.ImageSegmenter.create_from_options(vision.ImageSegmenterOptions(base_options=BaseOptions(model_asset_path='models/seg.tflite'),output_confidence_masks=True))
prev=[None]
def fgmask(arr):
    m=1-seg.segment(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.ascontiguousarray(arr))).confidence_masks[0].numpy_view()[...,0]
    if prev[0] is not None: m=m*0.7+prev[0]*0.3
    prev[0]=m; m=m.copy(); top=arr[:420].mean(2)>200; m[:420][top]=1
    return np.asarray(Image.fromarray((np.clip(m,0,1)*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(1.5)),dtype=np.float32)/255
def ease_back(p,s=1.7): p-=1; return p*p*((s+1)*p+s)+1
def shift(L,dx): return L if dx==0 else ImageChops.offset(L,dx,0)
def behind(img,n,ev):
    t=n/30; act=[s for s in SH if s[0]<=t<s[1]+0.2]
    if not act: prev[0]=None; return
    arr=np.asarray(img); fga=fgmask(arr)
    for e in ev:
        if e['i']<=n<e['end']: x0,y0,x1,y1=e['box']; fga[y0:y1,x0:x1]=1
    for s0,s1,l,r in act:
        k=(l,r)
        if k not in cache: cache[k]=build(l,r)
        fi=n-s0*30; al=min(1,fi/3)*max(0,min(1,(s1*30+6-n)/6))
        if l=='title': m=min(1,max(0,(fi-36)/6))   # сначала поверх Лилы, потом за ней
        else: m=1
        inv=Image.fromarray((255*(1-fga*m)).astype(np.uint8))
        for side,L,Dm in cache[k]:
            fj=fi-(4 if side=='R' else 0)       # правое слово чуть позже
            if fj<0: continue
            p=min(1,fj/8); dx=int((1-ease_back(p))*(-300 if side=='L' else 300)) if side!='T' else 0
            a=al*min(1,fj/3)
            for lay,col in ((Dm,DARK),(L,PINK)):
                A=ImageChops.multiply(shift(lay,dx),inv)
                if a<1: A=A.point(lambda v:int(v*a))
                img.paste(col,(0,0),A)
