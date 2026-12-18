import os
os.environ['OLDX']='0'
src=open('prev3.py').read().split("def title(cv,t): pass")[0]
exec(src)
def title(cv,t): pass
CANDLE=(CANDLE[0],CANDLE[1]*0)
im=Image.open(P+'stok/svecha_cut.png').convert('RGBA')
def sticker(im,pad=14):
    m=im.getchannel('A'); M=Image.new('L',(m.width+2*pad,m.height+2*pad),0); M.paste(m,(pad,pad))
    M=M.filter(ImageFilter.MaxFilter(2*pad-1)).filter(ImageFilter.GaussianBlur(1.5))
    S=Image.new('RGBA',M.size,(255,255,255,0)); S.putalpha(M); S.paste(im,(pad,pad),im); return S
SV=Image.open(P+'stok/svecha.png').convert('RGBA').crop((40,10,460,490)).resize((368,420),Image.LANCZOS)   # целой картинкой, без вырезания
SV=SV.resize((245,280),Image.LANCZOS)
CN=Image.open(P+'stok/cena.png').convert('RGBA').resize((364,280),Image.LANCZOS)
def pop(cv,img,t0,t,cx,cy):
    if t<t0 or t>=5.95: return
    p=min(1,(t-t0)/0.23); q=1-(1-p)**3; sc=0.85+0.15*q; al=min(1,p*2.5)
    s=img.resize((int(img.width*sc),int(img.height*sc)),Image.BICUBIC)
    a=np.asarray(s,np.float32); A=a[...,3:]/255*al
    x0=int(cx-s.width/2); y0=int(cy-s.height/2)
    cv[y0:y0+s.height,x0:x0+s.width]=cv[y0:y0+s.height,x0:x0+s.width]*(1-A)+a[...,:3]*A
def put_sv(cv,t):
    pop(cv,CN,3.96,t,410,345)   # «цене» — картинка цены
    pop(cv,SV,4.24,t,742,345)   # «свечки» — свечка
def fr2(t):
    cv=frame(t); put_sv(cv,t)
    if t>=4.86:   # красный крест поверх, как было
        q1=min(1,(t-4.86)/0.25); q2=min(1,max(0,(t-5.20)/0.22))
        ov=np.zeros((H,W),np.float32); x0,y0_,x1,y1_=610,195,875,495
        cv2.line(ov,(x0,y0_),(int(x0+(x1-x0)*q1),int(y0_+(y1_-y0_)*q1)),1.0,18,cv2.LINE_AA)
        if q2>0: cv2.line(ov,(x1,y0_),(int(x1+(x0-x1)*q2),int(y0_+(y1_-y0_)*q2)),1.0,18,cv2.LINE_AA)
        ov=cv2.GaussianBlur(ov,(0,0),1.2); cv[:]=cv*(1-ov[...,None])+np.float32([220,30,50])*ov[...,None]
    s_=cur_sub(t)
    if s_: subtitle(cv,s_,SUBR)
    return cv
if __name__=='__main__' and os.environ.get('KADRY','1')=='1':
    ims=[Image.fromarray(fr2(t).clip(0,255).astype(np.uint8)[:,97:983]).resize((443,960)) for t in (4.1,4.6,5.6)]
    C=Image.new('RGB',(3*300,650),'white')
    for i,m in enumerate(ims): C.paste(m.resize((295,640)),(i*300,5))
    C.save('/home/user/veg_bot/scenarii/rils1_montazh/kadry/svechka_stok.jpg',quality=88); print('ok')
