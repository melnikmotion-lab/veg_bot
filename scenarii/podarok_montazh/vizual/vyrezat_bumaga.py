import cv2,numpy as np,sys
def cut(fn,out,seeds,t0,t1):
    im=cv2.imread(fn).astype(np.float32)
    paper=np.median(im[:40,:40].reshape(-1,3),0) if 'pod' in fn else np.array([249,253,252],np.float32)
    paper=np.median(im[im.sum(2)>720].reshape(-1,3),0)
    d=np.sqrt(((im-paper)**2).sum(2))
    d=cv2.GaussianBlur(d,(0,0),1.2)
    near=(d<t1).astype(np.uint8)
    n,lab=cv2.connectedComponents(near,connectivity=4)
    bgids=set(lab[y,x] for x,y in seeds)-{0}
    bg=np.isin(lab,list(bgids))
    a=np.where(bg,np.clip((d-t0)/(t1-t0),0,1),1.0)
    # bring colour back from paper tint where semi-transparent
    im=np.clip((im-paper*(1-a[...,None]))/np.maximum(a,0.08)[...,None],0,255)
    rgba=np.dstack([im,(a*255)]).astype(np.uint8)
    cv2.imwrite(out,rgba); print(out,paper,bg.mean())
h,w=cv2.imread('shtory.jpg').shape[:2]
cut('shtory.jpg','shtory.png',[(w//2,h//2),(w//2,h-5)],6,26)
for p in ['pod2','pod3']:
    cut(p+'.jpg',p+'.png',[(5,5),(763,5),(5,1370),(763,1370)],10,34)
