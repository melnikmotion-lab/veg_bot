# Лила 22.12: её чатов в Телеграме не видно — выдуманные «Контакт» со светло-голубыми человечками
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
FD='/usr/share/fonts/opentype/inter/'
fN=ImageFont.truetype(FD+'Inter-SemiBold.otf',21); fM=ImageFont.truetype(FD+'Inter-Regular.otf',19)
fT=ImageFont.truetype(FD+'Inter-Regular.otf',17)
GRAY=(142,142,147)
MSG=[('Хорошо, до завтра','19:15'),('Спасибо большое!','19:11'),('Скинь, пожалуйста, адрес','19:03'),
     ('Договорились','18:54'),('Позвоню вечером','18:15'),('Ага, увидимся','17:28')]
def person(d,cx,cy,r):
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(222,237,251))
    hr=r*0.30; d.ellipse((cx-hr,cy-r*0.52-hr,cx+hr,cy-r*0.52+hr),fill=(150,198,240))
    d.chord((cx-r*0.58,cy+r*0.05,cx+r*0.58,cy+r*1.15),180,360,fill=(150,198,240))
def build(ref):
    """ref: кадр списка чатов 592×1280 (RGB uint8). Возвращает выдуманный кадр."""
    R=np.asarray(ref).astype(np.float32)
    S=4; W,H=592,1280
    big=Image.fromarray(ref).resize((W*S,H*S),Image.LANCZOS)
    im=Image.fromarray(ref).copy(); d=ImageDraw.Draw(im)
    # строки ниже бота SHE
    d.rectangle((0,546,W,H),fill='white')
    seps=[546,661,776,891,1006,1122,1237]
    for i in range(6):
        top=seps[i]; cy=top+58
        # гладкий кружок: рисуем крупно и уменьшаем
        a=Image.new('RGB',(96*S,96*S),'white'); person(ImageDraw.Draw(a),48*S,48*S,46*S); a=a.resize((96,96),Image.LANCZOS)
        m=Image.new('L',(96*S,96*S),0); ImageDraw.Draw(m).ellipse((2*S,2*S,94*S,94*S),fill=255); m=m.resize((96,96),Image.LANCZOS)
        im.paste(a,(70-48,cy-48),m)
        msg,tm=MSG[i]
        d.text((131,top+30),'Контакт',font=fN,fill=(0,0,0),anchor='lm')
        d.text((567,top+30),tm,font=fT,fill=GRAY,anchor='rm')
        d.text((131,top+60),msg,font=fM,fill=GRAY,anchor='lm')
        if i<5: d.line((131,seps[i+1]-1,W,seps[i+1]-1),fill=(222,222,226),width=1)
    # архив: подпись
    bgc=tuple(int(v) for v in ref[392,470]); d.rectangle((128,362,520,420),fill=bgc)
    d.text((131,375),'Контакт, Контакт, Контакт,',font=fM,fill=GRAY,anchor='lm')
    d.text((131,403),'Контакт, Контакт',font=fM,fill=GRAY,anchor='lm')
    F=np.asarray(im).astype(np.float32)
    # панель вкладок — стекло, значки с записи, без её фото
    py0,py1,px0,px1=1155,1245,30,562; r=(py1-py0)//2
    pill=np.zeros((H,W),np.float32); cv2.rectangle(pill,(px0+r,py0),(px1-r,py1),1,-1)
    cv2.circle(pill,(px0+r,(py0+py1)//2),r,1,-1); cv2.circle(pill,(px1-r,(py0+py1)//2),r,1,-1)
    pill=cv2.GaussianBlur(pill,(0,0),1.0)[...,None]
    hsv=cv2.cvtColor(R.astype(np.uint8),cv2.COLOR_RGB2HSV)
    cont=((hsv[...,1]>70)|(hsv[...,2]<150)).astype(np.uint8); cont=cv2.dilate(cont,np.ones((3,3),np.uint8)).astype(np.float32)
    cont=cont*(pill[...,0]>0.5); cont=cv2.GaussianBlur(cont,(0,0),0.8)[...,None]
    glass=np.float32([246,246,248])*0.82+cv2.GaussianBlur(F,(0,0),10)*0.18
    sel=np.zeros((H,W),np.float32); cv2.rectangle(sel,(286+30,py0+7),(430-30,py1-7),1,-1)
    cv2.circle(sel,(316,(py0+py1)//2),36,1,-1); cv2.circle(sel,(400,(py0+py1)//2),36,1,-1)
    sel=cv2.GaussianBlur(sel,(0,0),1.0)[...,None]; glass=glass*(1-sel*0.07)
    tab=glass*(1-cont)+R*cont
    F=F*(1-pill)+tab*pill
    im=Image.fromarray(np.clip(F,0,255).astype(np.uint8)); d=ImageDraw.Draw(im)
    def circ(cx,cy,rr,ring=None):
        a=Image.new('RGBA',(2*rr*S,2*rr*S),(0,0,0,0)); dd=ImageDraw.Draw(a)
        if ring: dd.ellipse((0,0,2*rr*S-1,2*rr*S-1),fill=ring); dd.ellipse((3*S,3*S,(2*rr-3)*S,(2*rr-3)*S),fill=tuple(int(v) for v in ref[cy,cx+rr+4]))
        m=Image.new('L',a.size,0); inner=3*S+S if ring else 0
        k=Image.new('RGB',a.size,(222,237,251)); person(ImageDraw.Draw(k),rr*S,rr*S,rr*S-inner)
        mm=Image.new('L',a.size,0); ImageDraw.Draw(mm).ellipse((inner,inner,2*rr*S-inner,2*rr*S-inner),fill=255)
        a.paste(k,(0,0),mm); a=a.resize((2*rr,2*rr),Image.LANCZOS); im.paste(a,(cx-rr,cy-rr),a)
    # её фото в «Настройках»
    circ(480,1190,20)
    # кружки историй у «Чаты»: выдуманные человечки
    prof0=R[90:150,204:208].mean(1).astype(np.uint8)
    im1=np.asarray(im).copy(); im1[90:150,210:310]=prof0[:,None,:]; im=Image.fromarray(im1)
    for cx in (285,261,236):
        rr=24; a=Image.new('RGBA',(2*rr*S,2*rr*S),(0,0,0,0)); dd=ImageDraw.Draw(a)
        dd.ellipse((0,0,2*rr*S-1,2*rr*S-1),fill=(52,170,220)); dd.ellipse((int(2.2*S),int(2.2*S),int((2*rr-2.2)*S),int((2*rr-2.2)*S)),fill=(255,255,255))
        k=Image.new('RGB',a.size,(222,237,251)); person(ImageDraw.Draw(k),rr*S,rr*S,(rr-4)*S)
        mm=Image.new('L',a.size,0); ImageDraw.Draw(mm).ellipse((4*S,4*S,(2*rr-4)*S,(2*rr-4)*S),fill=255)
        a.paste(k,(0,0),mm); a=a.resize((2*rr,2*rr),Image.LANCZOS); im.paste(a,(cx-rr,120-rr),a)
    # надписи папок убраны, «Все» оставлено
    prof=R[252:312,392:398].mean(1).astype(np.uint8)
    im2=np.asarray(im).copy(); im2[254:308,122:545]=prof[2:56][:,None,:]; im2[260:302,545:562]=prof[8:50][:,None,:]
    return Image.fromarray(im2)
if __name__=='__main__':
    ref=np.asarray(Image.open('/tmp/claude-0/s/947371704263/scratchpad/kar/tp/t80.png').convert('RGB'))
    build(ref).save('F0.png')
