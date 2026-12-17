import os
src=open('prev.py').read().split("out=P+")[0]
exec(src)
FF=P+'fonts/FiraSansCondensed-ExtraBold.ttf'
PINKF=np.float32([255,140,196]); GLOWC=np.float32([255,182,222])
def neon(cv,lines,cy=1430,size=118):
    f=ImageFont.truetype(FF,size); lh=int(size*1.05)
    L=Image.new('L',(W,H),0); d=ImageDraw.Draw(L)
    y0=cy-(len(lines)-1)*lh/2
    for i,s in enumerate(lines): d.text((W/2,y0+i*lh),s,font=f,fill=255,anchor='mm')
    a=np.asarray(L,np.float32)/255
    st=cv2.GaussianBlur(cv2.dilate(a,np.ones((29,29))),(0,0),5)           # белая обводка-свечение
    h=cv2.GaussianBlur(cv2.dilate(a,np.ones((61,61))),(0,0),120); h=h/max(h.max(),1e-6)
    g=(h**0.65*0.92)[...,None]                                                 # воздушный ореол без плотной середины
    cv[:]=cv*(1-g)+GLOWC*g
    st=np.clip(st*1.4,0,1); cv[:]=cv*(1-st[...,None])+255*st[...,None]
    cv[:]=cv*(1-a[...,None])+PINKF*a[...,None]
def title(cv,t): pass
SEQ=[(0.6,['не знаете']),(1.2,['не знаете','что подарить']),(1.6,['подруге']),(2.3,['Новый год?'])]
ims=[]
for t,ln in SEQ:
    cv=frame(t); neon(cv,ln)
    ims.append(Image.fromarray(cv.clip(0,255).astype(np.uint8)[:,97:983]).resize((443,960)))
C=Image.new('RGB',(4*300,650),'white')
for i,im in enumerate(ims): C.paste(im.resize((295,640)),(i*300,5))
C.save('/home/user/veg_bot/scenarii/rils1_montazh/kadry/zagolovok_siyanie.jpg',quality=88)
ims[2].save(P+'sek/k/p/neon_big.jpg',quality=90)
print('ok')
