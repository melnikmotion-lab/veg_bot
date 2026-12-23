# мягкие наплывы на резких сменах внутри записи (окно 8 кадров)
import glob,numpy as np
from PIL import Image
def run(D,th=3.0,w=4):
    fs=sorted(glob.glob(D+'/*.png')); sm=[np.asarray(Image.open(f).convert('L').resize((270,338))).astype(int) for f in fs]
    d=[0]+[np.abs(sm[i]-sm[i-1]).mean() for i in range(1,len(fs))]
    J=[i for i in range(len(fs)) if d[i]>th]; done=set()
    for j in J:
        if j in done: continue
        a=max(0,j-w); b=min(len(fs)-1,j+w-1)
        while b+1<len(fs) and d[b+1]>th: b+=1
        A=np.asarray(Image.open(fs[a])).astype(float); B=np.asarray(Image.open(fs[b])).astype(float)
        for k in range(a+1,b):
            p=(k-a)/(b-a); p=p*p*(3-2*p)
            Image.fromarray((A*(1-p)+B*p).round().astype('uint8')).save(fs[k]); done.add(k)
        print('наплыв',a,b)
