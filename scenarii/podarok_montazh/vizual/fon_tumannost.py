import numpy as np, cv2, subprocess, sys, os
W,H=1080,1920; FPS=25; DUR=float(os.environ.get('DUR','20')); N=int(DUR*FPS)
src=cv2.imread(sys.argv[1]); h0,w0=src.shape[:2]
k=W/w0; im=cv2.resize(src,(W,int(h0*k)),interpolation=cv2.INTER_LANCZOS4)
oy=(im.shape[0]-H)//2; im=im[oy:oy+H].astype(np.float32)
# центр воронки — самое светлое место после сильного размытия
g=cv2.GaussianBlur(cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_BGR2GRAY),(0,0),60)
g[:300]=0; g[1450:]=0; cyc,cxc=np.unravel_index(np.argmax(g),g.shape); print('центр',cxc,cyc)
# звёзды: маленькие яркие точки
gray=cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32)
th=gray-cv2.morphologyEx(gray,cv2.MORPH_OPEN,np.ones((7,7),np.uint8)).astype(np.float32)
smask=np.clip((th-14)/30,0,1)
base=im.copy()
op=cv2.morphologyEx(im.astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7),np.uint8)).astype(np.float32)
star=(im-op)*smask[...,None]; base=im-star
n,lab=cv2.connectedComponents((smask>0.05).astype(np.uint8))
rng=np.random.default_rng(3); ph=rng.uniform(0,6.28,n).astype(np.float32); sp=rng.uniform(1.2,2.8,n).astype(np.float32)
PH=ph[lab]; SP=sp[lab]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
dx,dy=xx-cxc,yy-cyc; r=np.sqrt(dx*dx+dy*dy); a0=np.arctan2(dy,dx)
# сугроб внизу неподвижен
still=np.clip((yy-1560)/90,0,1)
# угловая скорость: в середине быстрее, к краям медленнее (рад/с)
om=(0.035/(1+(r/260)**1.6))*(1-still)
# медленный дрейф облаков: плавное поле смещения
def nf(s,seed):
    z=np.random.default_rng(seed).standard_normal((H//s+3,W//s+3)).astype(np.float32)
    return cv2.resize(cv2.GaussianBlur(z,(0,0),1.2),(W,H),interpolation=cv2.INTER_CUBIC)
F=[nf(160,i) for i in range(4)]
out=sys.argv[2]
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
 '-c:v','libx264','-crf','10','-preset','medium','-pix_fmt','yuv444p',out],stdin=subprocess.PIPE)
for i in range(N):
    t=i/FPS; s1,c1=np.sin(t*0.25),np.cos(t*0.25)
    a=a0-om*t   # знак выбирается по ходу спирали
    mx=cxc+r*np.cos(a)+(F[0]*s1+F[1]*c1)*5*(1-still); my=cyc+r*np.sin(a)+(F[2]*s1+F[3]*c1)*5*(1-still)
    mx=mx.astype(np.float32); my=my.astype(np.float32)
    b=cv2.remap(base,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    st=cv2.remap(star,mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    tw=cv2.remap(np.stack([PH,SP],-1).astype(np.float32),mx,my,cv2.INTER_NEAREST,borderMode=cv2.BORDER_REFLECT)
    f=0.55+0.75*np.maximum(0,np.sin(t*tw[...,1]+tw[...,0]))
    fr=np.clip(b+st*f[...,None],0,255).astype(np.uint8)
    p.stdin.write(fr.tobytes())
p.stdin.close(); p.wait()
