import numpy as np,json
from scipy import ndimage
from PIL import Image
f=np.load('f270.npy').astype(np.int16)
ev=json.load(open('events.json'))
fix_end={1341:1541,1046:1142}
for e in ev:
    i=e['i']; e['end']=fix_end.get(i,e['end'])
    L=min(e['end']-1,i+40) if i!=1341 else i+3
    a=f[i+1:L].astype(np.int16)
    S=(a.max(0)-a.min(0)).max(2)<14
    x0,y0,x1,y1=[v//4 for v in e['box']]
    pad=6;x0=max(0,x0-pad);y0=max(0,y0-pad);x1=min(270,x1+pad);y1=min(480,y1+pad)
    if i>0:
        ch=np.abs(f[i+1]-f[i-1]).max(2)>18
    else:
        ch=np.abs(f[2]-f[30]).max(2)>18
    M=np.zeros_like(S); M[y0:y1,x0:x1]=(S&ch)[y0:y1,x0:x1]
    M=ndimage.binary_opening(M,iterations=1)
    lab,n=ndimage.label(M); s=ndimage.sum(M,lab,range(1,n+1)); M=lab==(np.argmax(s)+1)
    if i in (0,1055,1541):
        M=ndimage.binary_fill_holes(ndimage.binary_closing(M,iterations=3))
    else:
        ys,xs=np.nonzero(M)
        cols=[x for x in range(xs.min(),xs.max()+1) if M[:,x].sum()>0.5*M.sum(0).max()]
        rows=[y for y in range(ys.min(),ys.max()+1) if M[y].sum()>0.5*M.sum(1).max()]
        M=np.zeros_like(M); M[min(rows):max(rows)+1,min(cols):max(cols)+1]=1
    ys,xs=np.nonzero(M); X0,X1,Y0,Y1=xs.min()*4,(xs.max()+1)*4,ys.min()*4,(ys.max()+1)*4
    e['box']=[int(X0),int(Y0),int(X1),int(Y1)]
    np.save(f'pics/m{i}.npy',M[ys.min():ys.max()+1,xs.min():xs.max()+1])
    print(i,e['end'],e['box'])
json.dump(ev,open('events.json','w'))
