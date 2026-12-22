import numpy as np
from PIL import Image
D='/tmp/claude-0/s/947371704263/scratchpad/kar/vid/'
bg=Image.open(D+'vbg.png').convert('RGB')
a=np.asarray(bg).astype(int)
g=np.clip((a[:,:,1]-np.maximum(a[:,:,0],a[:,:,2]))/255.0,0,1)
g=np.clip(g*1.15,0,1)
ys,xs=np.nonzero(g>0.5); cx,cy=xs.mean(),ys.mean()
MASK=Image.fromarray((g*255).astype('uint8'))
# fill green with dark so edges blend
bgd=np.asarray(bg).astype(float); bgd=bgd*(1-g[...,None])+np.array([26,16,20])*g[...,None]
BG=Image.fromarray(bgd.astype('uint8'))
TXT=[Image.open(D+'vt%d.png'%i).convert('RGBA') for i in range(1,6)]
def screen(fr):
    W,H=362,804
    s=max(W/fr.width,H/fr.height); fr=fr.resize((round(fr.width*s),round(fr.height*s)),Image.LANCZOS)
    l=(fr.width-W)//2; fr=fr.crop((l,0,l+W,H))
    return fr.rotate(-3,resample=Image.BICUBIC,expand=True,fillcolor=(26,16,20))
def frame(fr,texts):
    """fr: PIL screen frame; texts: list of (idx,alpha)"""
    im=BG.copy(); sc=screen(fr)
    layer=Image.new('RGB',im.size,(26,16,20)); layer.paste(sc,(round(cx-sc.width/2),round(cy-sc.height/2)))
    im=Image.composite(layer,im,MASK).convert('RGBA')
    for i,al in texts:
        if al<=0: continue
        t=TXT[i]
        if al<1:
            t=t.copy(); t.putalpha(Image.fromarray((np.asarray(t)[:,:,3]*al).astype('uint8')))
        im.alpha_composite(t)
    return im.convert('RGB')
