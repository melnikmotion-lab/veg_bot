from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
import numpy as np
def font(path,size,var=None):
    f=ImageFont.truetype(path,size)
    if var: f.set_variation_by_name(var)
    return f
def text3d(tx,f,W=1080,depth=7,ext=(214,92,138),shadow=(150,40,90),top=(255,255,255),bot=(255,226,236)):
    pad=60; d=ImageDraw.Draw(Image.new('L',(1,1))); bb=d.textbbox((0,0),tx,font=f); tw,th=bb[2]-bb[0],bb[3]-bb[1]
    Wd=max(W,tw+2*pad); Hh=th+2*pad+depth
    x=(Wd-tw)/2-bb[0]; y=pad-bb[1]
    m=Image.new('L',(Wd,Hh),0); ImageDraw.Draw(m).text((x,y),tx,font=f,fill=255)
    out=Image.new('RGBA',(Wd,Hh),(0,0,0,0))
    # мягкая тень
    sh=Image.new('RGBA',(Wd,Hh),shadow+(0,)); sh.putalpha(m.filter(ImageFilter.MaxFilter(5)).point(lambda v:int(v*0.55)).filter(ImageFilter.GaussianBlur(9)))
    out.alpha_composite(sh,(0,0)); out.alpha_composite(sh,(0,depth+4)) if False else out.alpha_composite(sh.transform(sh.size,Image.AFFINE,(1,0,0,0,1,-(depth+3))))
    # выдавливание
    for k in range(depth,0,-1):
        t=k/depth; c=tuple(int(ext[i]*(1-0.25*t)) for i in range(3))
        L=Image.new('RGBA',(Wd,Hh),c+(0,)); L.putalpha(m.transform(m.size,Image.AFFINE,(1,0,0,0,1,-k))); out.alpha_composite(L)
    # лицо с градиентом
    g=np.zeros((Hh,Wd,3),np.uint8); ys=np.linspace(0,1,Hh)[:,None]
    yy=np.clip((np.arange(Hh)-pad)/max(th,1),0,1)[:,None]
    for i in range(3): g[...,i]=(top[i]*(1-yy)+bot[i]*yy).astype(np.uint8)
    face=Image.fromarray(g).convert('RGBA'); face.putalpha(m); out.alpha_composite(face)
    # блик сверху
    hl=ImageChops.subtract(m,m.transform(m.size,Image.AFFINE,(1,0,0,0,1,-2))).point(lambda v:int(v*0.7))
    H_=Image.new('RGBA',(Wd,Hh),(255,255,255,0)); H_.putalpha(hl); out.alpha_composite(H_)
    return out
