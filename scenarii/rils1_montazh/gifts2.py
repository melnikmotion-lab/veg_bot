# подарки из акварельной картинки Лилы (up/stack.jpg), вырезаны cut/cutgift.py
import numpy as np,cv2,os
from PIL import Image,ImageFilter,ImageDraw
D=os.path.dirname(os.path.abspath(__file__))+'/up/'
# (файл, увеличение, линия низа крышки в координатах вырезки)
SPEC=[('g_A.png',1.25,None),
      ('g_H.png',1.30,None),('g_F.png',1.40,None)]
def build(fn,sc,lidpoly):
    im=Image.open(D+fn).convert('RGBA'); w,h=im.size
    # белый бумажный край, как у других наклеек
    a=im.split()[3]; ed=a.filter(ImageFilter.MaxFilter(5))
    st=Image.new('RGBA',im.size,(255,252,248,0)); st.putalpha(ed); im=Image.alpha_composite(st,im)
    pad=40; CW,CH=w+2*pad,h+pad+30
    def place(x):
        c=Image.new('RGBA',(CW,CH),(0,0,0,0)); c.alpha_composite(x,(pad,pad)); return c.resize((int(CW*sc),int(CH*sc)),Image.LANCZOS)
    if lidpoly is None:
        return [place(im),place(Image.new('RGBA',im.size,(0,0,0,0)))]
    m=Image.new('L',im.size,0); ImageDraw.Draw(m).polygon(lidpoly,fill=255)
    mm=np.asarray(m.filter(ImageFilter.GaussianBlur(0.6)),np.float32)/255
    arr=np.asarray(im).astype(np.float32)
    lid=arr.copy(); lid[...,3]*=mm; body=arr.copy(); body[...,3]*=1-mm
    return [place(Image.fromarray(body.astype(np.uint8))),place(Image.fromarray(lid.astype(np.uint8)))]
GIFTS3=[build(*s) for s in SPEC]
