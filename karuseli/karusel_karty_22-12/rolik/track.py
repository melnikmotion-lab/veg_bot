import numpy as np
from PIL import Image
def nf(t): return 'N/%05d.jpg'%(round((t-6.9)*60)+1)
def card(a):
    a=a.astype(int); R,G,B=a[...,0],a[...,1],a[...,2]
    m=(R>195)&(R-G>35)&(B>140)&(G>110); m[:150]=False
    cols=np.nonzero(m.sum(0)>25)[0]; rows=np.nonzero(m.sum(1)>25)[0]
    if len(cols)<20 or len(rows)<20: return None
    return (cols.min(),rows.min(),cols.max(),rows.max())
if __name__=='__main__':
    for a,b in [(39.5,40.3),(43.5,45.0),(47.5,48.9)]:
        t=a
        while t<b:
            print(round(t,2),card(np.asarray(Image.open(nf(t)).convert('RGB')))); t+=0.1
