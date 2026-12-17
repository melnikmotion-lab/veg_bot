import numpy as np,cv2,sys
from PIL import Image
r=np.asarray(Image.open(sys.argv[1]).convert('RGB')).astype(np.uint8)
P={'A':[(133,560),(155,540),(160,515),(185,500),(215,505),(235,480),(275,478),(285,510),(310,520),(318,540),(312,570),(310,600),(322,640),(325,690),(300,700),(260,705),(215,714),(170,705),(135,690)],
 'H':[(1158,585),(1195,565),(1198,545),(1230,546),(1262,540),(1290,555),(1305,575),(1322,582),(1330,600),(1340,620),(1336,632),(1320,632),(1320,652),(1265,672),(1200,668),(1158,655)],
 'F':[(898,588),(908,575),(910,552),(945,546),(978,556),(1000,557),(1030,557),(1040,578),(1058,600),(1058,620),(1056,682),(995,708),(940,700),(898,680)]}
EX={'A':[(224,503),(243,503),(243,517),(224,517)]}
g=cv2.cvtColor(r,cv2.COLOR_RGB2GRAY); ink=(g<120).astype(np.uint8)
inkd=cv2.dilate(ink,np.ones((3,3),np.uint8))
n,lab=cv2.connectedComponents((1-inkd).astype(np.uint8),connectivity=4)
for k,poly in P.items():
    pm=np.zeros(g.shape,np.uint8); cv2.fillPoly(pm,[np.int32(poly)],1)
    keep=np.zeros(g.shape,np.uint8)
    if k in EX: cv2.fillPoly(pm,[np.int32(EX[k])],0)
    ins=np.bincount(lab[pm>0].ravel(),minlength=n); tot=np.bincount(lab.ravel(),minlength=n)
    for i in np.where(ins>0)[0]:
        if i==0 or ins[i]/tot[i]<0.8: continue
        reg=lab==i
        if r[reg].min(1).mean()>236: continue  # бумага
        keep|=reg
    m=keep|(cv2.dilate(keep,np.ones((5,5),np.uint8))&inkd)
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8))&pm
    nn,l2,st,_=cv2.connectedComponentsWithStats(m)
    big=1+np.argmax(st[1:,4]); m=(l2==big).astype(np.uint8)
    # заполнить дыры
    ff=m.copy(); h,w=m.shape; msk=np.zeros((h+2,w+2),np.uint8); cv2.floodFill(ff,msk,(0,0),1); m=m|(1-ff)
    a=cv2.GaussianBlur(m.astype(np.float32),(0,0),0.7)
    ys,xs=np.where(m); y0,y1,x0,x1=ys.min()-4,ys.max()+5,xs.min()-4,xs.max()+5
    rgba=np.dstack([r,(a*255).astype(np.uint8)])[y0:y1,x0:x1]
    Image.fromarray(rgba).save(sys.argv[2]+'/g_%s.png'%k)
    print(k,rgba.shape,x0,y0)
