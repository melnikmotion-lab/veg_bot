# коробка «Тайный сад» и рядом веер карт (16.6–18.3)
FAN_N=[20,21,30,31,32]
FAN_C={n:_card(n,560) for n in FAN_N}
def card_rgba(img,h):
    w=int(img.shape[1]*h/img.shape[0]); c=cv2.resize(img,(w,h),interpolation=cv2.INTER_AREA); return c,rmask(w,h,max(4,h//30))
def rot_paste(cv,c,m,cx,cy,ang,piv_dy,op=1,shad=0.3):
    """поворот карты вокруг точки ниже её центра на piv_dy"""
    h,w=m.shape; S=int(max(h,w)*3.4); P=(S/2,S/2)
    M=cv2.getRotationMatrix2D((w/2,h/2+piv_dy),ang,1); M[0,2]+=S/2-w/2; M[1,2]+=S/2-(h/2+piv_dy)
    r=cv2.warpAffine(c*m[...,None],M,(S,S)); a=cv2.warpAffine(m,M,(S,S)); r=r/np.maximum(a,1e-4)[...,None]
    x=int(cx-S/2); y=int(cy+piv_dy-S/2)
    sh=cv2.GaussianBlur(a,(0,0),14)*shad*op; paste(cv,np.zeros_like(r)+np.float32([120,50,80]),sh,x+6,y+14)
    paste(cv,r,a,x,y,op)
FX,FY,FH=655,700,390
BXC,BYC,BHC=355,730,520
def fan_scene(cv,t):
    u=t-16.6; e=eio((u-0.25)/0.7)           # карты выезжают из-за коробки и раскрываются
    n=len(FAN_N)
    for i,num in enumerate(FAN_N):
        k=i-(n-1)/2; ang=-k*13*e; dx=(FX-BXC)*e+k*26*e
        c,m=card_rgba(FAN_C[num],FH)
        rot_paste(cv,c,m,BXC+dx,FY+(1-e)*60,ang,FH*0.55,min(1,u/0.25))
    sc=0.85+0.15*ease(u/0.25)
    r,a=box_rgba(-18+6*math.sin(u*1.6),-6,BHC*sc)
    shadow_ell(cv,BXC,BYC+BHC*0.52,BHC*0.33,0.35*min(1,u/0.25))
    paste(cv,r,a,BXC-r.shape[1]/2,BYC-r.shape[0]/2,min(1,u/0.15))
