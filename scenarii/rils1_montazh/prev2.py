import os
src=open('prev.py').read().split("out=P+")[0]
exec(src)
INTER='/usr/share/fonts/opentype/inter/Inter-Black.otf'
PK=np.float32([242,141,183])
def bigword(cv,txt,cy=1420,size=128,maxw=830):
    f=ImageFont.truetype(INTER,size)
    tw=f.getbbox(txt)[2]
    if tw>maxw: f=ImageFont.truetype(INTER,int(size*maxw/tw))
    L=Image.new('L',(W,H),0); ImageDraw.Draw(L).text((W/2,cy),txt,font=f,fill=255,anchor='mm')
    a=np.asarray(L,np.float32)/255; cv[:]=cv*(1-a[...,None])+PK*a[...,None]
SEQ=[(0.3,'НЕ ЗНАЕТЕ,'),(1.1,'ЧТО ПОДАРИТЬ'),(1.6,'ПОДРУГЕ'),(2.1,'НА НОВЫЙ'),(2.4,'ГОД?')]
def title(cv,t): pass
out=P+'sek/k/p/'; ims=[]
for t,txt in SEQ:
    cv=frame(t); bigword(cv,txt)
    im=Image.fromarray(cv.clip(0,255).astype(np.uint8)[:,97:983]).resize((443,960)); im.save(out+'w_%s.jpg'%t,quality=88); ims.append(im)
C=Image.new('RGB',(5*300,650),'white')
for i,im in enumerate(ims): C.paste(im.resize((295,640)),(i*300,5))
C.save('/home/user/veg_bot/scenarii/rils1_montazh/kadry/zagolovok_po_slovam.jpg',quality=88)
print('ok')
