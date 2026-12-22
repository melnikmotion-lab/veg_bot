# Слайд «Прямо в вашем телефоне!» — запись Лилы 22.12 (n.mp4) + итог и «Мои расклады» из записи 16.12
import subprocess,os,glob,sys,numpy as np
from PIL import Image,ImageDraw
D='/tmp/claude-0/s/947371704263/scratchpad/kar/vid2/'; os.chdir(D)
sys.path.insert(0,'/tmp/claude-0/s/947371704263/scratchpad/kar/vid'); from comp import frame as comp
from tgf import build
FPS=30; XF=9   # кадров на наплыв
def nf(t): return D+'N/%05d.jpg'%(round((t-6.9)*60)+1)
def of(t): return D+'O/%05d.jpg'%(round((t-117.9)*60)+1)
SRC={'N':nf,'O':of}
cache={}
def load(p):
    if p not in cache:
        if len(cache)>60: cache.clear()
        cache[p]=Image.open(p).convert('RGB')
    return cache[p]
# --- Телеграм: выдуманные чаты, живые только строка SHE и часы
REF=np.asarray(load(nf(8.0)))
FAKE=np.asarray(build(REF)).copy()
def tg(im):
    a=np.asarray(im); o=FAKE.copy()
    o[431:545]=a[431:545]; o[:62]=a[:62]
    return Image.fromarray(o)
# --- куски: (src, a, b, speed, text, xf_in, tgfake) ; hold: b=None, speed=длительность
P=[('N',7.0,8.95,1,0,0,1),
   ('SLIDE',8.95,9.8,0.45,0,0,0),
   ('N',9.8,None,0.6,0,0,0),
   ('N',9.8,11.3,1,0,0,0),
   ('N',13.0,14.95,1,0,1,0),
   ('N',31.9,33.6,1,0,1,0),
   ('N',33.6,34.95,1,1,0,0),
   ('N',34.95,37.3,1.2,2,0,0),
   ('N',37.3,39.47,0.6,2,0,0),
   ('N',39.5,39.62,0.4,2,1,0),
   ('N',39.62,40.4,1,2,0,0),
   ('N',40.4,43.8,1.25,2,0,0),
   ('N',43.8,45.1,1,2,0,0),
   ('N',45.1,47.8,1.25,2,0,0),
   ('N',47.8,49.0,1,2,0,0),
   ('N',49.0,51.0,1.3,2,0,0),
   ('N',51.0,52.93,1,3,0,0),
   ('O',120.45,121.7,1,3,1,0),
   ('O',121.7,None,2.0,3,0,0),
   ('N',55.3,None,1.4,4,1,0),
   ('O',118.0,119.0,1,4,1,0),
   ('O',119.0,None,1.6,4,0,0)]
# --- рамки нажатий: (src, t0, t1, box | 'track')
OL=[('N',7.5,8.62,(376,484,530,528)),
    ('N',9.8,10.6,(24,524,568,672)),
    ('N',13.3,14.55,'poly'),
    ('N',32.2,33.05,(156,1064,436,1134)),
    ('N',34.1,34.85,(24,512,566,632)),
    ('N',37.35,37.9,(308,644,432,808)),
    ('N',38.1,38.59,(164,1020,292,1184)),
    ('N',38.62,39.09,(164,644,292,808)),
    ('N',39.64,39.92,'track'),
    ('N',44.0,44.6,'track'),
    ('N',48.0,48.48,'track'),
    ('N',51.6,52.93,(24,732,568,804)),
    ('N',55.3,55.31,(24,332,568,448))]
def cardbox(a):
    a=a.astype(int); R,G,B=a[...,0],a[...,1],a[...,2]
    m=(R>195)&(R-G>35)&(B>140)&(G>110); m[:150]=False
    rows=np.nonzero(m.sum(1)>150)[0]; cols=np.nonzero(m.sum(0)>25)[0]
    if len(rows)<5: return None
    return (int(cols.min()),int(rows.min()),int(cols.max()),int(rows.min())+455)
# --- список кадров: (src,t) или ('SLIDE',p)
seq=[]   # элементы: dict(fr=(src,t), text, xf)
for (s,a,b,sp,ti,xf,tf) in P:
    if s=='SLIDE':
        n=round(sp*FPS); its=[{'fr':('SLIDE',(i+1)/n),'text':ti,'tg':0} for i in range(n)]
    elif b is None:
        n=round(sp*FPS); its=[{'fr':(s,a),'text':ti,'tg':tf} for i in range(n)]
    else:
        n=round((b-a)/sp*FPS); its=[{'fr':(s,a+i*sp/FPS),'text':ti,'tg':tf} for i in range(n)]
    if xf: its[0]['xf']=1
    seq.append(its)
# склейка с наплывами
out=[]
for its in seq:
    if its[0].get('xf') and out:
        for k in range(XF):
            o=out[len(out)-XF+k]; o['B']=its[k]; o['mix']=(k+1)/(XF+1)
        out.extend(its[XF:])
    else: out.extend(its)
N=len(out); print('кадров',N,N/FPS)
# рамки: видимость по кадрам
def visible(item,ol):
    s,t=item['fr']; return s==ol[0] and ol[1]-1e-6<=t<=ol[2]+1e-6
POLY=np.load('box_cont.npy')
oalpha=[[0.0]*N for _ in OL]; obox=[[None]*N for _ in OL]
for j,ol in enumerate(OL):
    fs=[i for i in range(N) if visible(out[i],ol)]
    if not fs: print('нет кадров для рамки',ol); continue
    f0,f1=fs[0],fs[-1]
    last=None
    for i in range(max(0,f0),min(N,f1+6)):
        fo=3 if ol[3]=='track' else 6
        if i>f1+fo: break
        al=min(1,(i-f0+1)/5) if i<=f1 else max(0,(f1+fo-i)/fo)
        if ol[3]=='track':
            if i<=f1:
                b=cardbox(np.asarray(load(SRC['N'](out[i]['fr'][1]))))
                last=b if b else last
            b=last
        elif ol[3]=='poly': b=POLY
        else: b=ol[3]
        oalpha[j][i]=al; obox[j][i]=b
def ring(im,box,al,scale):
    if box is None or al<=0: return im
    if isinstance(box,np.ndarray):
        S=3; L=Image.new('RGBA',(im.width*S,im.height*S),(0,0,0,0)); pts=[(float(x)*scale*S,float(y)*scale*S) for x,y in box]
        ImageDraw.Draw(L).line(pts+[pts[0],pts[1]],fill=(229,30,40,int(255*al)),width=int(round(6*scale*S)),joint='curve')
        L=L.resize(im.size,Image.LANCZOS); im=im.convert('RGBA'); im.alpha_composite(L); return im.convert('RGB')
    S=3; x0,y0,x1,y1=[v*scale for v in box]; pad=5*scale
    x0-=pad;y0-=pad;x1+=pad;y1+=pad
    L=Image.new('RGBA',(im.width*S,im.height*S),(0,0,0,0))
    ImageDraw.Draw(L).rounded_rectangle((x0*S,y0*S,x1*S,y1*S),radius=16*scale*S,outline=(229,30,40,int(255*al)),width=int(round(6*scale*S)))
    L=L.resize(im.size,Image.LANCZOS)
    im=im.convert('RGBA'); im.alpha_composite(L); return im.convert('RGB')
SLB=tg(load(nf(8.95))); SLT=load(nf(9.8))
def ease(p): return 1-(1-p)**3
def get(item,i):
    s,t=item['fr']
    if s=='SLIDE':
        p=ease(t); W,H=SLT.size; y=round(H*(1-p))
        base=Image.blend(SLB,Image.new('RGB',SLB.size,(0,0,0)),0.25*p)
        top=SLT.crop((0,62,W,H)); m=Image.new('L',top.size,0); ImageDraw.Draw(m).rounded_rectangle((0,0,W-1,H+40),radius=22,fill=255)
        base.paste(top,(0,62+y),m)
        sb=Image.blend(SLB.crop((0,0,W,62)),SLT.crop((0,0,W,62)),p); base.paste(sb,(0,0))
        return base
    im=load(SRC[s](t))
    if item.get('tg'): im=tg(im)
    if im.size!=(592,1280): im=im.resize((592,1280),Image.LANCZOS)
    return im
# надписи
tchg=[]; 
for i in range(N):
    ti=out[i]['text']
    if not tchg or tchg[-1][1]!=ti: tchg.append((i,ti))
def textw(fi):
    w={}
    for j,(s0,ti) in enumerate(tchg):
        fin=1.0 if j==0 else np.clip((fi-s0-0.15*FPS)/(0.35*FPS),0,1)
        e=tchg[j+1][0] if j+1<len(tchg) else 10**9
        v=min(fin,np.clip((e-fi)/(0.25*FPS),0,1))
        if v>0: w[ti]=v
    return list(w.items())
os.makedirs('out',exist_ok=True)
for f in glob.glob('out/*.png'): os.remove(f)
for i in range(N):
    it=out[i]; im=get(it,i)
    for j in range(len(OL)):
        if obox[j][i] is not None and oalpha[j][i]>0 and it['fr'][0]==OL[j][0]: im=ring(im,obox[j][i],oalpha[j][i],1)
    if 'B' in it:
        im2=get(it['B'],i); im=Image.blend(im,im2,it['mix'])
    comp(im,textw(i)).save('out/%04d.png'%i)
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i','out/%04d.png','-c:v','libx264','-crf','14','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart','slajd_telefon.mp4'],check=True)
print('ok')
