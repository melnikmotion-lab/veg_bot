from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np, cv2
def font(path,size,var=None):
    f=ImageFont.truetype(path,size)
    if var: f.set_variation_by_name(var)
    return f
def chrome(tx,f,W=1080,k=3,outline=(120,30,80),bevel=5.0):
    """Розовый хром: объёмные буквы с бликами, тёмно-ягодная обводка и тень для читаемости."""
    pad=50; bb=ImageDraw.Draw(Image.new('L',(1,1))).textbbox((0,0),tx,font=f); tw,th=bb[2]-bb[0],bb[3]-bb[1]
    Wd=max(W,tw+2*pad); Hh=th+2*pad
    fb=ImageFont.truetype(f.path,f.size*k)
    try: fb.set_variation_by_axes(f.get_variation_axes() and [a['default'] for a in f.get_variation_axes()])
    except: pass
    if hasattr(f,'_var'): fb.set_variation_by_name(f._var)
    m=Image.new('L',(Wd*k,Hh*k),0); ImageDraw.Draw(m).text((((Wd-tw)/2-bb[0])*k,(pad-bb[1])*k),tx,font=fb,fill=255)
    M=np.asarray(m,np.float32)/255
    d=cv2.distanceTransform((M>0.5).astype(np.uint8),cv2.DIST_L2,5)
    h=np.clip(d/(bevel*k),0,1); h=np.sin(h*np.pi/2); h=cv2.GaussianBlur(h,(0,0),k*0.8)
    gy,gx=np.gradient(h*bevel*k)
    n=np.dstack([-gx,-gy,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True)
    Y=np.clip((np.arange(Hh*k)[:,None]/k-pad)/th,0,1)*np.ones((1,Wd*k))
    base=np.zeros(Y.shape+(3,),np.float32)
    for i,(t_,b_) in enumerate(zip((255,255,255),(250,200,222))): base[...,i]=t_*(1-Y)+b_*Y
    band=np.exp(-((Y-0.58)/0.07)**2)[...,None]; base=base*(1-0.25*band)+np.array([225,140,180])*0.25*band
    slope=np.clip((1-n[...,2])*3,0,1)[...,None]
    up=np.clip(-n[...,1]*1.5+0.5,0,1)[...,None]
    edge=np.array([255,240,248])*up+np.array([150,45,100])*(1-up)
    col=base*(1-slope)+edge*slope
    L=np.array([-0.5,-0.7,0.6]); L/=np.linalg.norm(L)
    spec=np.clip((n*L).sum(2),0,1)**40
    col=np.clip(col+spec[...,None]*255,0,255)
    face=Image.fromarray(col.astype(np.uint8)).convert('RGBA'); face.putalpha(m)
    face=face.resize((Wd,Hh),Image.LANCZOS)
    ms=m.resize((Wd,Hh),Image.LANCZOS)
    out=Image.new('RGBA',(Wd,Hh),(0,0,0,0))
    sh=Image.new('RGBA',(Wd,Hh),(90,20,60,0)); sh.putalpha(ms.filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.GaussianBlur(8)).point(lambda v:int(v*0.6)))
    out.alpha_composite(sh,(0,5))
    ol=Image.new('RGBA',(Wd,Hh),outline+(0,)); ol.putalpha(ms.filter(ImageFilter.MaxFilter(5)))
    out.alpha_composite(ol); out.alpha_composite(face)
    return out
