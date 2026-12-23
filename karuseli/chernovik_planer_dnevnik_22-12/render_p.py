# Видео-слайды планера 2 и 3: записи Лилы 23.12 внутри телефона
import subprocess,os,glob,sys,numpy as np
from PIL import Image,ImageDraw
R='/tmp/claude-0/s/947371704263/scratchpad/rec/'; K='/tmp/claude-0/s/947371704263/scratchpad/kar/'
os.chdir(R); FPS=30; XF=12
which=sys.argv[1]   # p2 | p3
cache={}
def load(p):
    if p not in cache:
        if len(cache)>80: cache.clear()
        cache[p]=Image.open(p).convert('RGB')
    return cache[p]
def fr(v,t): return R+'V%d/%05d.jpg'%(v,int(round(t*FPS))+1)
BGS={}
def bginfo(name):
    if name not in BGS:
        bg=Image.open(K+'g_%s.png'%name).convert('RGB'); a=np.asarray(bg).astype(int)
        g=np.clip(np.clip((a[:,:,1]-np.maximum(a[:,:,0],a[:,:,2]))/255.0,0,1)*1.15,0,1)
        ys,xs=np.nonzero(g>0.5)
        bgd=a*(1-g[...,None])+np.array([26,16,20])*g[...,None]
        BGS[name]=(Image.fromarray(bgd.astype('uint8')),Image.fromarray((g*255).astype('uint8')),xs.mean(),ys.mean())
    return BGS[name]
def screen(f):
    W,H=362,804
    s=max(W/f.width,H/f.height); f=f.resize((round(f.width*s),round(f.height*s)),Image.LANCZOS)
    l=(f.width-W)//2; f=f.crop((l,0,l+W,H))
    return f.rotate(-3,resample=Image.BICUBIC,expand=True,fillcolor=(26,16,20))
def comp(f,name):
    BG,M,cx,cy=bginfo(name); sc=screen(f)
    layer=Image.new('RGB',BG.size,(26,16,20)); layer.paste(sc,(round(cx-sc.width/2),round(cy-sc.height/2)))
    return Image.composite(layer,BG,M)
def ring(im,box,al):
    if al<=0: return im
    S=3; x0,y0,x1,y1=box; pad=5
    L=Image.new('RGBA',(im.width*S,im.height*S),(0,0,0,0))
    ImageDraw.Draw(L).rounded_rectangle(((x0-pad)*S,(y0-pad)*S,(x1+pad)*S,(y1+pad)*S),radius=16*S,outline=(229,30,40,int(255*al)),width=6*S)
    L=L.resize(im.size,Image.LANCZOS); im=im.convert('RGBA'); im.alpha_composite(L); return im.convert('RGB')
# фальшивый Телеграм для v2
sys.path.insert(0,R)
FAKE=None
def tg(im):
    global FAKE
    if FAKE is None:
        from tgf2 import build
        FAKE=np.asarray(build(np.asarray(load(fr(2,1.0))))).copy()
    a=np.asarray(im); o=FAKE.copy(); o[349:580]=a[349:580]; o[:62]=a[:62]; return Image.fromarray(o)
# куски: (bg, v, a, b|None, speed|hold_seconds, xf, tg); рамки: (v, t0, t1, box)
if which=='p2':
    P=[('s2p1',3,0.0,None,3.0,0,0),('s2p1',3,0.0,9.6,1,0,0),
       ('s2p2',4,7.0,None,1.5,1,0),('s2p2',4,7.0,9.6,1,0,0),('s2p2',4,14.7,17.2,1,1,0),('s2p2',4,17.2,None,1.5,0,0),
       ('s2p2',4,24.6,27.8,1,1,0),('s2p2',4,27.8,None,1.5,0,0),
       ('s2p3',5,0.3,9.3,1,1,0),('s2p3',5,12.7,14.6,1,1,0),('s2p3',5,14.6,None,1.5,0,0),
       ('s2p4',6,8.0,None,4.5,1,0),('s2p4',6,15.1,None,5.5,1,0)]
    OL=[(3,1.85,2.37,(24,630,306,690)),(3,2.45,2.93,(314,704,504,762)),(3,3.8,4.3,(14,704,306,762)),
        (4,7.2,9.5,(40,432,552,504)),(4,15.2,15.9,(45,765,547,839)),
        (5,0.75,1.3,(396,598,444,646)),(5,2.9,3.47,(24,944,568,1034)),(5,4.8,5.37,(258,1052,334,1132)),(5,8.0,8.57,(48,1019,544,1124))]
elif which=='d3':
    P=[('s3d1',2,0.0,None,4.0,0,1),('s3d1',2,0.0,2.25,1,0,1),
       ('s3d2',7,7.4,None,1.0,1,0),('s3d2',7,7.4,8.5,1,0,0),('s3d2',7,13.4,None,1.0,1,0),('s3d2',7,13.4,14.5,1,0,0),('s3d2',7,14.5,None,1.5,0,0),
       ('s3d3',7,19.0,20.7,1,1,0),('s3d3',7,20.7,None,1.0,0,0),('s3d3',7,26.0,29.5,1,1,0),('s3d3',7,29.5,None,1.5,0,0),
       ('s3d4',8,8.3,None,1.0,1,0),('s3d4',8,8.3,9.3,1,0,0),('s3d4',8,9.3,40.2,3,0,0),('s3d4',8,40.2,43.0,1,0,0),('s3d4',8,43.0,None,1.0,0,0)]
    OL=[(2,1.6,2.25,(374,398,534,448)),(7,7.6,8.13,(24,980,568,1131)),(7,13.45,13.85,(25,1052,568,1127)),
        (7,19.3,19.9,(506,215,566,275)),(7,26.5,27.0,(24,600,568,693)),(7,27.6,28.1,(24,706,568,795)),
        (7,28.25,28.73,(24,808,568,890)),(7,28.8,29.23,(24,903,568,987)),
        (8,8.4,8.85,(50,320,560,420)),(8,9.4,40.1,(40,334,565,428)),(8,40.45,40.92,(504,658,574,734))]
else:
    P=[('s3n1',2,0.0,None,6.0,0,1),('s3n1',2,0.0,2.25,1,0,1),
       ('s3n2',2,5.6,None,1.0,1,0),('s3n2',2,5.6,6.77,1,0,0),('s3n2',2,7.35,12.6,1,1,0),('s3n2',2,12.6,None,1.5,0,0)]
    OL=[(2,1.6,2.25,(374,398,534,448)),(2,6.2,6.77,(24,810,568,960))]
seq=[]
for (bg,v,a,b,sp,xf,t) in P:
    if b is None: its=[dict(bg=bg,v=v,t=a,tg=t,hold=1) for i in range(round(sp*FPS))]
    else: its=[dict(bg=bg,v=v,t=a+i*sp/FPS,tg=t) for i in range(round((b-a)/sp*FPS))]
    if xf: its[0]['xf']=1
    seq.append(its)
out=[]
for its in seq:
    if its[0].get('xf') and out:
        for k in range(XF):
            o=out[len(out)-XF+k]; o['B']=its[k]; o['mix']=(k+1)/(XF+1)
        out.extend(its[XF:])
    else: out.extend(its)
# петля: последние кадры наплывом в первый
for k in range(XF):
    o=out[len(out)-XF+k]; o['B']=dict(out[0]); o['B'].pop('B',None); o['mix']=(k+1)/(XF+1)
N=len(out); print('кадров',N,N/FPS)
def alpha(it,ol):
    if it['v']!=ol[0] or it.get('hold'): return 0
    t=it['t']
    if t<ol[1]-1e-6 or t>ol[2]+0.2: return 0
    if t<=ol[2]: return min(1,(t-ol[1])*FPS/5+0.2)
    return max(0,1-(t-ol[2])/0.2)
def get(it):
    im=load(fr(it['v'],it['t']))
    if it['tg']: im=tg(im)
    if it['v']==7 and 13.3<=it['t']<=14.08:
        a=np.asarray(im).astype(float).copy(); y0,y1,x0,x1=858,892,260,338
        top=a[y0-1,x0:x1]; bot=a[y1,x0:x1]
        for y in range(y0,y1):
            w=(y-y0+1)/(y1-y0+1); a[y,x0:x1]=top*(1-w)+bot*w
        im=Image.fromarray(a.astype('uint8'))
    for ol in OL: im=ring(im,ol[3],alpha(it,ol))
    return comp(im,it['bg'])
D=R+'out_'+which; os.makedirs(D,exist_ok=True)
for f in glob.glob(D+'/*.png'): os.remove(f)
for i,it in enumerate(out):
    im=get(it)
    if 'B' in it: im=Image.blend(im,get(it['B']),it['mix'])
    im.save(D+'/%04d.png'%i)
import smooth; smooth.run(D)
subprocess.run(['ffmpeg','-v','error','-y','-framerate','30','-i',D+'/%04d.png','-c:v','libx264','-crf','16','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart',R+which+'.mp4'],check=True)
print('ok')
