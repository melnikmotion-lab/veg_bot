# первые 39 кадров: полоса субтитров берётся из исходника Лилы без субтитров (up/clip.mov, сдвиг 2.362 с),
# цвет подогнан под её монтаж
import numpy as np
from PIL import Image
R=np.fromfile('up/raw40.rgb',np.uint8).reshape(-1,1920,1080,3); C=np.load('up/C.npy')
y0,y1=200,420; f=np.ones(y1-y0,np.float32); r=np.linspace(0,1,40); f[:40]=r; f[-40:]=r[::-1]; F=f[:,None,None]
def corr(x):
    x=x.reshape(-1,3).astype(np.float32)/255; a,g,b=x.T
    X=np.stack([a,g,b,a*a,g*g,b*b,a*g,g*b,a*b,np.ones_like(a)],1)
    return np.clip(X@C*255,0,255)
def erase(img,n):
    if n>38: return img
    a=np.asarray(img).copy(); src=corr(R[n,y0:y1]).reshape(y1-y0,1080,3)
    a[y0:y1]=(a[y0:y1]*(1-F)+src*F).astype(np.uint8)
    return Image.fromarray(a)
