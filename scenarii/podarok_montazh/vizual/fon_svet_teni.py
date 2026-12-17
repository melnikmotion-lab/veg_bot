import numpy as np, cv2, sys, os, subprocess, math
W,H=1080,1920; FPS=25; DUR=float(os.environ.get('DUR','20')); N=max(1,int(DUR*FPS))
kind,out=sys.argv[1],sys.argv[2]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
def nf(s,seed):
    z=np.random.default_rng(seed).standard_normal((H//s+3,W//s+3)).astype(np.float32)
    return cv2.resize(cv2.GaussianBlur(z,(0,0),1.0),(W,H),interpolation=cv2.INTER_CUBIC)
F=[nf(140,i) for i in range(4)]
if kind=='svet':
    im=cv2.resize(cv2.imread('svet.jpg'),(W,H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    HZ=int(615*H/853)
    g=cv2.GaussianBlur(cv2.cvtColor(im.astype(np.uint8),cv2.COLOR_BGR2GRAY),(0,0),40); g[HZ-100:]=0
    cy_,cx_=np.unravel_index(np.argmax(g),g.shape); print('свет',cx_,cy_)
    r=np.hypot(xx-cx_,yy-cy_); ang=np.arctan2(yy-cy_,xx-cx_)
    glow=np.exp(-(r/380)**2)[...,None]
    hp=np.clip(im-cv2.GaussianBlur(im,(0,0),12),0,None)      # тонкие лучи и блики
    fl=np.clip((yy-HZ)/80,0,1)
    def frame(t):
        # пол: пятна света чуть колышутся
        mx=xx+(F[0]*math.sin(t*0.6)+F[1]*math.cos(t*0.6))*7*fl; my=yy+(F[2]*math.sin(t*0.5)+F[3]*math.cos(t*0.5))*4*fl
        b=cv2.remap(im,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
        # лучи мерцают: каждый угол в своём ритме
        sh=0.6+0.4*np.sin(ang*23+t*1.3)*np.sin(ang*9-t*0.9)
        b=b+hp*(sh[...,None]-0.6)*1.6*(1-fl[...,None])
        # свет в середине тихо дышит
        b=b+glow*(18*math.sin(t*2*math.pi/5))
        return b
else:
    src=cv2.imread('teni.jpg'); s=H/src.shape[0]
    im=cv2.resize(src,(int(src.shape[1]*s),H),interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
    x0=(im.shape[1]-W)//2-90; im=im[:,x0:x0+W]
    HZ=int(810*s); print('пол с',HZ)
    near=np.clip(np.abs(yy-HZ)/40,0,1)     # линия стены и пола стоит на месте
    # тени качаются как от ветра: сильнее вверху стены и внизу пола
    amp=near*(10+8*np.clip((HZ-yy)/HZ,0,1))
    def frame(t):
        a=math.sin(t*2*math.pi/6)*0.7+math.sin(t*2*math.pi/3.7+1)*0.3
        mx=xx+amp*(a+0.4*(F[0]*math.sin(t*0.7)+F[1]*math.cos(t*0.7)))
        my=yy+amp*0.35*(F[2]*math.sin(t*0.5)+F[3]*math.cos(t*0.5))
        return cv2.remap(im,mx.astype(np.float32),my.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
gr=np.random.default_rng(1).normal(0,1.2,(H,W,1)).astype(np.float32)
def fin(b): return np.clip(b+gr,0,250).astype(np.uint8)
if out.endswith('.png'): cv2.imwrite(out,fin(frame(float(os.environ.get('T','0'))))); sys.exit()
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','10','-pix_fmt','yuv444p',out],stdin=subprocess.PIPE)
for i in range(N): p.stdin.write(fin(frame(i/FPS)).tobytes())
p.stdin.close(); p.wait()
