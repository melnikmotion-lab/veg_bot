import cv2,numpy as np,subprocess,os,math,sys
W,H=1080,1920;FPS=25;DUR=float(os.environ.get('DUR','19.6'));N=int(DUR*FPS)
POD=os.environ.get('POD','pod3')
# небо: цвет скал с карты 19
sky=cv2.imread('nebo.jpg')[:,:,::-1].astype(np.float32)
sky=cv2.resize(sky,(W,int(1376*W/768)),interpolation=cv2.INTER_CUBIC)[:H]
tgt=np.array([32,74,108],np.float32)
sky=(sky-sky.reshape(-1,3).mean(0))*1.15+tgt
sky=np.clip(sky,0,255)
def load(fn,w):
    a=cv2.imread(fn,cv2.IMREAD_UNCHANGED).astype(np.float32)
    h=int(a.shape[0]*w/a.shape[1]); a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA)
    return a[...,2::-1].copy(),a[...,3]/255
cr,ca=load(os.environ.get('SHT','shtory.png'),W); cr,ca=cr[:H],ca[:H]
TOPK=float(os.environ.get('TOPK','1'))
if TOPK!=1:
    Y0=340; yo=np.arange(H,dtype=np.float32); y1=Y0*TOPK
    ys=np.where(yo<y1, yo/TOPK, Y0+(yo-y1)*(H-Y0)/(H-y1)).astype(np.float32)
    mx,my=np.meshgrid(np.arange(W,dtype=np.float32),ys)
    cr=cv2.remap(cr,mx,my,cv2.INTER_AREA if False else cv2.INTER_LINEAR); ca=cv2.remap(ca,mx,my,cv2.INTER_LINEAR)
SX=float(os.environ.get('SX','1'))
if SX!=1:
    xs=((np.arange(W,dtype=np.float32)-W/2)/SX+W/2).astype(np.float32)
    mx,my=np.meshgrid(xs,np.arange(H,dtype=np.float32))
    cr=cv2.remap(cr,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); ca=cv2.remap(ca,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
pr,pa=load((POD if POD in ('pod2','pod3') else 'pod3')+'.png',768)
ys,xs=np.where(pa>0.5); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
pr,pa=pr[y0-20:y1+30,x0-20:x1+20],pa[y0-20:y1+30,x0-20:x1+20]
s=float(os.environ.get('PODW','600'))/pr.shape[1]; pr=cv2.resize(pr,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); pa=cv2.resize(pa,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
PX_=(W-pr.shape[1])//2+int(os.environ.get('PODX','0')); PY_=H-pr.shape[0]-int(os.environ.get('PODB','10'))
def grp(fn,w,flip=False):
    r,a=load(fn,768); ys,xs=np.where(a>0.5); r,a=r[ys.min()-10:ys.max()+15,xs.min()-10:xs.max()+10],a[ys.min()-10:ys.max()+15,xs.min()-10:xs.max()+10]
    if flip: r,a=r[:,::-1].copy(),a[:,::-1].copy()
    k=w/r.shape[1]; return cv2.resize(r,None,fx=k,fy=k,interpolation=cv2.INTER_AREA),cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
GW=int(os.environ.get('GW','250'))
l_=grp(os.environ.get('GL','pod3.png'),GW); r_=grp(os.environ.get('GR','pod2.png'),GW)
SIDE=[(l_[0],l_[1],int(os.environ.get('GX','100')),H-l_[1].shape[0]-int(os.environ.get('GB','20'))),
      (r_[0],r_[1],W-GW-int(os.environ.get('GX','100')),H-r_[1].shape[0]-int(os.environ.get('GB','20')))]
SHC=np.array([14,30,52],np.float32)
MANY=[]
for it in os.environ.get('GIFTS','').split(';'):
    if not it: continue
    fn,w,x,b,fl=it.split(':'); w,x,b=int(w),int(x),int(b); g=grp(fn,w,fl=='1')
    if x<0: x=W+x-w
    MANY.append((g[0],g[1],x,H-g[1].shape[0]-b))
def put(cv,rgb,a,x,y,sh=True,off=(7,11),blur=10,sa=0.5):
    h,w=a.shape
    if sh:
        s_=cv2.GaussianBlur(a,(0,0),blur)*sa
        M=np.float32([[1,0,off[0]],[0,1,off[1]]]); s_=cv2.warpAffine(s_,M,(w,h))
        reg=cv[y:y+h,x:x+w]; reg[:]=reg*(1-s_[...,None])+SHC*s_[...,None]
    reg=cv[y:y+h,x:x+w]; reg[:]=reg*(1-a[...,None])+rgb*a[...,None]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
fy=(yy/H)**1.6
def sway(t):
    ph=np.where(xx<W/2,0.0,2.1)
    dx=12*fy*np.sin(2*math.pi*t/6.5+ph)+3*fy*np.sin(yy/260-t*1.7+ph)
    mx=(xx-dx).astype(np.float32)
    return cv2.remap(cr,mx,yy,cv2.INTER_LINEAR),cv2.remap(ca,mx,yy,cv2.INTER_LINEAR)
# снег
rng=np.random.default_rng(7)
def flakes(n,r0,r1,v0,v1):
    return [dict(x=rng.uniform(0,W),y=rng.uniform(-50,H),r=rng.uniform(r0,r1),v=rng.uniform(v0,v1),A=rng.uniform(6,22),w=rng.uniform(0.3,0.9),p=rng.uniform(0,6.3)) for _ in range(n)]
FAR=flakes(240,1.6,2.8,35,60); MID=flakes(110,3.2,4.8,60,95); NEAR=flakes(22,6,8.5,100,140)
spr={}
def sprite(r):
    k=round(r*4)/4
    if k not in spr:
        S=int(k*2+6); g=np.mgrid[0:S,0:S].astype(np.float32)-(S-1)/2; d=np.sqrt(g[0]**2+g[1]**2)
        spr[k]=np.clip(k+0.6-d,0,1)
    return spr[k]
def drawsnow(cv,L,t):
    for f in L:
        y=(f['y']+f['v']*t)%(H+60)-30; x=(f['x']+f['A']*math.sin(t*f['w']+f['p']))%W
        sp=sprite(f['r']); S=sp.shape[0]; ix,iy=int(x-S/2),int(y-S/2)
        if ix<0 or iy<0 or ix+S>W or iy+S>H: continue
        reg=cv[iy:iy+S,ix:ix+S]; reg[:]=reg*(1-sp[...,None])+255*sp[...,None]
OUT=os.environ.get('OUT','bg_paper.mp4'); ONE=os.environ.get('ONE')
enc=None if ONE else subprocess.Popen(['ffmpeg','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','12','-preset','fast','-pix_fmt','yuv444p',OUT],stdin=subprocess.PIPE)
for i in range(1 if ONE else N):
    t=float(ONE) if ONE else i/FPS
    cv=sky.copy()
    drawsnow(cv,FAR,t); drawsnow(cv,MID,t)
    r_,a_=sway(t)
    s_=cv2.GaussianBlur(a_,(0,0),10); s_=np.where(xx<W/2,np.roll(s_,10,1),np.roll(s_,-10,1)); s_=np.roll(s_,12,0)*float(os.environ.get('CSA','0.55'))
    cv[:]=cv*(1-s_[...,None])+np.float32([4,8,16])*s_[...,None]
    put(cv,r_,a_,0,0,sh=False)
    if POD in ('side','left'):
        for (gr,ga,gx,gy) in (SIDE[:1] if POD=='left' else SIDE): put(cv,gr,ga,gx,gy,off=(5,7),blur=6)
    elif POD=='many':
        for (gr,ga,gx,gy) in MANY:
            h_,w_=ga.shape; cy_=gy+h_-12; sh_=np.zeros((90,w_+80),np.float32)
            cv2.ellipse(sh_,(sh_.shape[1]//2,45),(int(w_*0.56),int(10+w_*0.04)),0,0,360,1.0,-1)
            sh_=cv2.GaussianBlur(sh_,(0,0),7)*float(os.environ.get('SHA','0.55'))
            y0=cy_-45; x0=gx-40; reg=cv[y0:y0+90,x0:x0+w_+80]; sh_=sh_[:reg.shape[0],:reg.shape[1]]; reg[:]=reg*(1-sh_[...,None])+np.float32([4,8,16])*sh_[...,None]
            put(cv,gr,ga,gx,gy,off=(4,5),blur=4,sa=0.35)
    elif POD!='none': put(cv,pr,pa,PX_,PY_,off=(6,9),blur=8)
    drawsnow(cv,NEAR,t)
    o=np.clip(cv,0,255).astype(np.uint8)
    if ONE: cv2.imwrite(OUT,o[...,::-1]); break
    enc.stdin.write(o.tobytes())
if enc: enc.stdin.close(); enc.wait()
