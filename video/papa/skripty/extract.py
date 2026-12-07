import numpy as np,subprocess,json
from scipy import ndimage
from PIL import Image
f=np.load('f270.npy').astype(np.int16); N=len(f)
ev=[0,29,190,370,392,417,466,610,718,808,888,1046,1055,1096,1213,1233,1254,1341,1541,1754,1784,1809,1842]
def full(i,n):
    p=subprocess.run(['ffmpeg','-v','error','-i','src/papa.mp4','-vf',f"select='between(n,{i},{i+n-1})'",'-vsync','0','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(p,np.uint8).reshape(-1,1920,1080,3)
out=[]
import os; os.makedirs('pics',exist_ok=True)
for i in ev:
    st=np.ones(f.shape[1:3],bool)
    for k in range(1,9): st&=np.abs(f[i+k]-f[i+1]).max(2)<20
    # end: first frame where region changes
    pre=f[i-1] if i>0 else None
    ch=np.abs(f[i+1]-pre).max(2)>30 if i>0 else np.ones_like(st)
    m=st&ch; m[:90]=0
    m=ndimage.binary_opening(m,iterations=2)
    lab,n=ndimage.label(m); 
    if i==0:
        # use disappearance at 24
        m=(np.abs(f[22]-f[26]).max(2)>30)&st; m[:90]=0; m=ndimage.binary_opening(m,iterations=2)
    m=ndimage.binary_closing(m,iterations=6); m=ndimage.binary_fill_holes(m)
    lab,n=ndimage.label(m); sizes=ndimage.sum(m,lab,range(1,n+1))
    keep=[k+1 for k,s in enumerate(sizes) if s>400]
    m=np.isin(lab,keep)
    ys,xs=np.nonzero(m); x0,x1,y0,y1=xs.min(),xs.max()+1,ys.min(),ys.max()+1
    reg=m[y0:y1,x0:x1]
    ref=f[i+4][y0:y1,x0:x1]
    end=N
    for k in range(i+9,N):
        if np.abs(f[k][y0:y1,x0:x1]-ref).max(2)[reg].mean()>25: end=k;break
    fr=full(i+3,1)[0]
    X0,X1,Y0,Y1=x0*4,x1*4,y0*4,y1*4
    a=Image.fromarray((reg*255).astype(np.uint8)).resize((X1-X0,Y1-Y0),Image.BILINEAR)
    rgba=np.dstack([fr[Y0:Y1,X0:X1],np.array(a)])
    Image.fromarray(rgba,'RGBA').save(f'pics/{i}.png')
    out.append(dict(i=i,end=end,box=[int(X0),int(Y0),int(X1),int(Y1)]))
    print(i,end,X0,Y0,X1,Y1)
json.dump(out,open('events.json','w'))
