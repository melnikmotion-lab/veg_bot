import numpy as np,math
from PIL import Image,ImageDraw,ImageFilter
rng=np.random.default_rng(3)
def tex(im,amt=10):
    a=np.asarray(im).astype(np.float32); n=rng.normal(0,1,a.shape[:2]).astype(np.float32)
    import cv2; n=cv2.GaussianBlur(n,(0,0),1.2)*amt+cv2.GaussianBlur(rng.normal(0,1,a.shape[:2]).astype(np.float32),(0,0),8)*amt*2
    a[...,:3]=np.clip(a[...,:3]+n[...,None],0,255); return Image.fromarray(a.astype(np.uint8),'RGBA')
def make_gift(w,h,col,rib,S=2):
    w,h=w*S,h*S; lh=int(h*0.24); pad=90*S; CW,CH=w+2*pad,h+lh+2*pad+60*S
    x0=pad; yb=CH-pad//3-h  # верх корпуса
    body=Image.new('RGBA',(CW,CH),(0,0,0,0)); d=ImageDraw.Draw(body)
    dk=tuple(int(c*0.86) for c in col)
    d.rounded_rectangle((x0,yb,x0+w,yb+h),10*S,fill=col+(255,))
    d.rectangle((x0+int(w*0.72),yb,x0+w-6*S,yb+h-6*S),fill=dk+(255,))  # тень сбоку
    d.rounded_rectangle((x0,yb,x0+w,yb+h),10*S,outline=(255,255,255,255),width=0)
    rw=int(w*0.14); d.rectangle((x0+w//2-rw//2,yb,x0+w//2+rw//2,yb+h),fill=rib+(255,))
    d.rectangle((x0,yb,x0+w,yb+int(h*0.06)),fill=tuple(int(c*0.8) for c in col)+(255,))
    lid=Image.new('RGBA',(CW,CH),(0,0,0,0)); d=ImageDraw.Draw(lid)
    lx0,lx1,ly0=x0-10*S,x0+w+10*S,yb-lh
    d.rounded_rectangle((lx0,ly0,lx1,yb+4*S),8*S,fill=col+(255,))
    d.rectangle((x0+int(w*0.74),ly0+4*S,lx1-4*S,yb),fill=dk+(255,))
    d.rectangle((x0+w//2-rw//2,ly0,x0+w//2+rw//2,yb+4*S),fill=rib+(255,))
    # бант
    cx,cy=x0+w//2,ly0+2*S; L=int(min(w,1.0*h)*0.42); rd=tuple(int(c*0.75) for c in rib)
    for sg in (-1,1):
        loop=[(cx,cy)]+[(cx+sg*(L*0.95*math.sin(a)**0.9*1.05),cy-L*0.55*math.sin(2*a)*0.9-L*0.25*math.sin(a)) for a in np.linspace(0.05,math.pi-0.05,30)]
        loop=[(cx,cy)]+[(cx+sg*L*(0.5-0.5*math.cos(a))*1.0,cy-L*0.42*math.sin(a)-L*0.18*(0.5-0.5*math.cos(a))) for a in np.linspace(0,2*math.pi,50)]
        d.polygon(loop,fill=rib+(255,))
        inner=[(cx+sg*L*(0.5-0.5*math.cos(a))*0.6+sg*L*0.18,cy-L*0.2*math.sin(a)-L*0.16) for a in np.linspace(0,2*math.pi,40)]
        d.polygon(inner,fill=rd+(255,))
        d.polygon([(cx,cy),(cx+sg*L*0.55,cy+L*0.75),(cx+sg*L*0.32,cy+L*0.7),(cx+sg*L*0.2,cy+L*0.82)],fill=rib+(255,))
    d.ellipse((cx-L*0.17,cy-L*0.2,cx+L*0.17,cy+L*0.12),fill=rd+(255,))
    out=[]
    for im in (body,lid):
        im=tex(im,6)
        a=im.split()[3]; ed=a.filter(ImageFilter.MaxFilter(9*S//2*2+1))  # белый бумажный край
        st=Image.new('RGBA',im.size,(255,252,248,0)); st.putalpha(ed); st=Image.alpha_composite(st,im)
        out.append(st.resize((CW//S,CH//S),Image.LANCZOS))
    return out
if __name__=='__main__':
    G=[make_gift(250,190,(242,168,182),(110,150,195)),make_gift(290,270,(236,140,160),(140,28,52)),make_gift(240,210,(156,190,222),(236,140,160))]
    bg=Image.new('RGBA',(1100,700),(40,70,105,255)); x=0
    for b,l in G: bg.alpha_composite(b,(x,700-b.height)); bg.alpha_composite(l,(x,700-b.height)); x+=b.width-60
    bg.convert('RGB').save('gifts_t.jpg')
