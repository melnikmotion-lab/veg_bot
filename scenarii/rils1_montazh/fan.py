# 16.6–18.3: веер как в сторис 4 «Она называется «Тайный сад»» (karuseli/storis/storis_4, 1.12):
# 9 карт, шаг 8°, центр сверху. Карты из списка Лилы, без 3, 4, 10 (они дальше переворачиваются)
FAN_N=[3,26,36,14,13,38,34,40,37]   # как в сторис 4 (Лила 18.12)
FS=0.85; FH=int(400*FS); FPIV=int(500*FS)        # в сторис: карта 400, ось на 700 от верха
FCX,FTOP=540,520                                  # центр веера и верх средней карты
FAN_C={}
def card_rgba(img,h):
    w=int(img.shape[1]*h/img.shape[0]); c=cv2.resize(img,(w,h),interpolation=cv2.INTER_AREA); return c,rmask(w,h,max(4,h//30))
def rot_paste(cv,c,m,cx,cy,ang,piv_dy,op=1,shad=0.3):
    """поворот карты вокруг точки ниже её центра на piv_dy"""
    h,w=m.shape; S=int(2*(abs(piv_dy)+max(h,w))+40); P=(S/2,S/2)
    M=cv2.getRotationMatrix2D((w/2,h/2+piv_dy),ang,1); M[0,2]+=S/2-w/2; M[1,2]+=S/2-(h/2+piv_dy)
    r=cv2.warpAffine(c*m[...,None],M,(S,S)); a=cv2.warpAffine(m,M,(S,S)); r=r/np.maximum(a,1e-4)[...,None]
    x=int(cx-S/2); y=int(cy+piv_dy-S/2)
    sh=cv2.GaussianBlur(a,(0,0),14)*shad*op; paste(cv,np.zeros_like(r)+np.float32([120,50,80]),sh,x+6,y+14)
    paste(cv,r,a,x,y,op)

def fan_scene(cv,t):
    u=t-16.6; e=eio((u-0.15)/0.65)
    if not FAN_C:
        for n in FAN_N: FAN_C[n]=card_rgba(_card(n,560),FH)
    order=sorted(range(9),key=lambda i:-abs(i-4))   # края снизу, центр сверху
    for i in order:
        k=i-4; c,m=FAN_C[FAN_N[i]]
        rot_paste(cv,c,m,FCX,FTOP+FH/2+(1-ease(u/0.3))*40,-k*8*e,FPIV,min(1,u/0.2),shad=0.35)
