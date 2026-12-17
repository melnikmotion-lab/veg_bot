# светлая розовая студия: дальняя стена плавно переходит в пол, мягкие тени от солнца на полу
import numpy as np, cv2, sys, os, subprocess, math
W,H=1080,1920; FPS=25; DUR=float(os.environ.get('DUR','20')); N=max(1,int(DUR*FPS)); HZ=1080
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); u=xx/W; v=yy/H
def mix(a,b,t): return a*(1-t[...,None])+np.array(b,np.float32)*t[...,None]
# стена: слева сверху глубже, справа светлее (свет из окна справа)
wl=np.clip(u*0.8+v*0.5,0,1)
wall=mix(np.full((H,W,3),(236,176,195),np.float32),(253,214,224),np.clip(wl*1.3,0,1))
wall=mix(wall,(254,238,242),np.clip((u-0.55)*1.6+(0.45-v)*0.6,0,1)**1.5)
# пол
fl=np.clip((yy-HZ)/(H-HZ),0,1)
floor=mix(np.full((H,W,3),(252,222,230),np.float32),(254,241,245),np.clip(fl*1.4,0,1))
t_=np.clip((yy-(HZ-160))/320,0,1); t_=t_*t_*(3-2*t_)
base=mix(wall,(0,0,0),np.zeros_like(u)); base=wall*(1-t_[...,None])+floor*t_[...,None]
# светлая полоса там, где стена уходит в пол
base=mix(base,(255,236,240),0.35*np.exp(-((yy-HZ+40)/110)**2))
# тени: рисуем на «полу сверху», потом кладём в перспективе
S=2400; rng=np.random.default_rng(7); shapes=[]
for _ in range(22):
    shapes.append((rng.uniform(0,S),rng.uniform(0,S),rng.uniform(60,190),rng.uniform(300,800),rng.uniform(-30,30)+35,rng.uniform(0,6.28),rng.uniform(0.15,0.35)))
src=np.float32([[0,0],[S,0],[S,S],[0,S]])
dst=np.float32([[-900,HZ-60],[W+900,HZ-60],[W+300,H+500],[-300,H+500]])
Mp=cv2.getPerspectiveTransform(src,dst)
floorm=np.clip((yy-(HZ-90))/200,0,1)
def shadow(t):
    m=np.zeros((S//4,S//4),np.float32)
    for x,y,a,b,ang,ph,w in shapes:
        sw=math.sin(t*w+ph)*6
        cv2.ellipse(m,(int(x/4+sw),int(y/4)),(int(a/4),int(b/4)),ang+sw*0.8,0,360,1.0,-1)
    m=cv2.GaussianBlur(m,(0,0),3.5); m=cv2.resize(m,(S,S),interpolation=cv2.INTER_LINEAR)
    p=cv2.warpPerspective(m,Mp,(W,H))
    # ближе — чётче, дальше — мягче
    p=p*0.65+cv2.GaussianBlur(p,(0,0),14)*0.35
    return np.clip(p,0,1)*floorm
SHC=np.array((244,190,208),np.float32)
gr=np.random.default_rng(1).normal(0,1.6,(H,W,1)).astype(np.float32)
def frame(t):
    s=shadow(t)[...,None]*0.75
    im=base*(1-s)+(base*SHC/255)*s
    return np.clip(im+gr,0,250).astype(np.uint8)
if __name__=='__main__':
    out=sys.argv[1]
    if out.endswith('.png'): cv2.imwrite(out,cv2.cvtColor(frame(0),cv2.COLOR_RGB2BGR)); sys.exit()
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','10','-pix_fmt','yuv444p',out],stdin=subprocess.PIPE)
    for i in range(N): p.stdin.write(frame(i/FPS).tobytes())
    p.stdin.close(); p.wait()
