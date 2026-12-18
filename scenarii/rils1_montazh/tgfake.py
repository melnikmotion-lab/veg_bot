# 18.12 Лила: её чаты Телеграма не видно — выдуманные контакты с аватарками-буквами, как у людей без фото
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
FD='/usr/share/fonts/opentype/inter/'
fN=ImageFont.truetype(FD+'Inter-SemiBold.otf',40); fM=ImageFont.truetype(FD+'Inter-Regular.otf',38)
fT=ImageFont.truetype(FD+'Inter-Regular.otf',33); fA=ImageFont.truetype(FD+'Inter-SemiBold.otf',62)
fS=ImageFont.truetype(FD+'Inter-SemiBold.otf',30); fB=ImageFont.truetype(FD+'Inter-SemiBold.otf',30)
GR={'r':((255,136,94),(255,81,106)),'o':((255,205,106),(255,168,92)),'v':((130,177,255),(102,95,255)),
    'g':((160,222,126),(84,203,104)),'c':((83,237,214),(40,201,183)),'b':((114,213,253),(42,158,241)),'p':((224,162,243),(214,105,237))}
ROWS=[('Катя','Завтра в 10, как договорились','14:33','r','К',0),
      ('Мама','Позвони, как освободишься','14:32','o','М',0),
      ('Аня Морозова','Спасибо за рецепт!','14:30','v','АМ',2),
      ('Йога по утрам','Марина: занятие завтра в 8:00','14:23','g','ЙУ',12),
      ('Оля','Фото с выходных','14:23','c','О',0),
      ('Дарья Ким','Хорошо, до встречи','14:01','b','ДК',0),
      ('Книжный клуб','Лена: следующая встреча в четверг','13:25','p','КК',0)]
def avatar(d,img,cx,cy,r,col,txt,font):
    g=np.zeros((2*r,2*r,3),np.float32); a,b=np.float32(GR[col][0]),np.float32(GR[col][1])
    k=np.linspace(0,1,2*r,dtype=np.float32)[:,None,None]; g[:]=a*(1-k)+b*k
    m=Image.new('L',(8*r,8*r),0); ImageDraw.Draw(m).ellipse((0,0,8*r-1,8*r-1),fill=255); m=m.resize((2*r,2*r),Image.LANCZOS)
    img.paste(Image.fromarray(g.astype(np.uint8)),(cx-r,cy-r),m)
    d.text((cx,cy+2),txt,font=font,fill='white',anchor='mm')
MSG=[('Хорошо, до завтра','14:33'),('Спасибо большое!','14:32'),('Скинь, пожалуйста, адрес','14:30'),
     ('Договорились','14:23'),('Фото','14:23'),('Позвоню вечером','14:01'),('Ага, увидимся','13:25')]
def person(d,cx,cy,r):   # Лила 18.12: на аватарке образный человечек, светло-голубой
    d.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(222,237,251))
    hr=r*0.30; d.ellipse((cx-hr,cy-r*0.52-hr,cx+hr,cy-r*0.52+hr),fill=(150,198,240))
    d.chord((cx-r*0.58,cy+r*0.05,cx+r*0.58,cy+r*1.15),180,360,fill=(150,198,240))
    d.rectangle((cx-r*0.58,cy+r*0.60,cx+r*0.58,cy+r*0.62),fill=(150,198,240))
def build():
    W,H=1170,2532; ov=Image.new('RGB',(W,H),(255,255,255)); d=ImageDraw.Draw(ov)
    for i in range(7):   # Лила 18.12: все светло-голубые, «Контакт», пустое поле — взгляд сразу на боты SHE
        top=1081+i*228; cy=top+114
        person(d,138,cy,90)   # Лила 18.12: «Контакт» и обычные сообщения
        msg,tm=MSG[i]
        d.text((260,top+56),'Контакт',font=fN,fill=(0,0,0),anchor='lm')
        d.text((1118,top+56),tm,font=fT,fill=(142,142,147),anchor='rm')
        d.text((260,top+116),msg,font=fM,fill=(142,142,147),anchor='lm')
        d.line((260,top+227,W,top+227),fill=(222,222,226),width=2)
    return np.asarray(ov).astype(np.float32)
OV=None; REF=None
def apply(img,ref):
    """img, ref — кадры записи 1170×2532 RGB float; ref — эталонный кадр списка чатов"""
    global OV
    if OV is None: OV=build()
    out=img.copy()
    # список чатов ниже закреплённых ботов: заменяем там, где кадр совпадает с эталоном (во время выезда приложения — не трогаем)
    y0=1079
    diff=np.abs(img[y0:]-ref[y0:]).mean(2); m=(diff<22).astype(np.float32)
    m=cv2.erode(m,np.ones((9,9),np.uint8)); m=cv2.GaussianBlur(m,(0,0),3)[...,None]
    fake=OV[y0:].copy()
    # панель вкладок (стекло) поверх списка: значки и подписи — с записи, фон — размытая смесь
    px0,px1,py0,py1=64,1106,2284-y0,2452-y0
    pill=np.zeros(fake.shape[:2],np.float32); cv2.rectangle(pill,(px0+84,py0),(px1-84,py1),1,-1)
    cv2.circle(pill,(px0+84,(py0+py1)//2),84,1,-1); cv2.circle(pill,(px1-84,(py0+py1)//2),84,1,-1)
    pill=cv2.GaussianBlur(pill,(0,0),1.5)[...,None]
    src=ref[y0:]; hsv=cv2.cvtColor(src.astype(np.uint8),cv2.COLOR_RGB2HSV)
    cont=((hsv[...,1]>70)|(hsv[...,2]<150)).astype(np.uint8); cont=cv2.dilate(cont,np.ones((5,5),np.uint8)).astype(np.float32)
    cont[:, :]=cont*(pill[...,0]>0.5); cont[:, :135]=0; cont=cv2.GaussianBlur(cont,(0,0),1.2)[...,None]
    glass=np.float32([246,246,248])*0.82+cv2.GaussianBlur(fake,(0,0),20)*0.18
    sel=np.zeros(fake.shape[:2],np.float32); cv2.rectangle(sel,(566+60,py0+14),(846-60,py1-14),1,-1)
    cv2.circle(sel,(566+60,(py0+py1)//2),70,1,-1); cv2.circle(sel,(846-60,(py0+py1)//2),70,1,-1)
    sel=cv2.GaussianBlur(sel,(0,0),1.5)[...,None]; glass=glass*(1-sel*0.07)
    tab=glass*(1-cont)+src*cont
    fake=fake*(1-pill)+tab*pill
    # её аватарка в «Настройках» — оставить с записи
    out[y0:]=img[y0:]*(1-m)+fake*m
    # кружки историй вверху — выдуманные буквы
    if not hasattr(apply,'st'):
        s=Image.fromarray(ref[180:296,404:612].astype(np.uint8)); d=ImageDraw.Draw(s)
        bg=tuple(int(v) for v in ref[240,404]); d.rectangle((0,0,208,116),fill=bg)
        for cx in (160,112,62):
            d.ellipse((cx-46,58-46,cx+46,58+46),fill=(42,158,241)); d.ellipse((cx-41,58-41,cx+41,58+41),fill=bg)
            person(d,cx,58,37)
        apply.st=np.asarray(s).astype(np.float32)
    ys,xs=slice(180,296),slice(404,612)
    m2=(np.abs(img[ys,xs]-ref[ys,xs]).mean(2)<22).astype(np.float32); m2=cv2.GaussianBlur(cv2.erode(m2,np.ones((5,5),np.uint8)),(0,0),2)[...,None]
    out[ys,xs]=img[ys,xs]*(1-m2)+apply.st*m2
    if not hasattr(apply,'fb'):   # пилюля папок без надписей: цвет по строкам взят с чистого места внутри неё
        fb=ref[498:614,245:1097].copy(); prof=ref[498:614,1060:1067].mean(1)
        fm=np.zeros(fb.shape[:2],np.float32); fm[:,:822]=1; fm[22:92,:]=1
        fm=cv2.GaussianBlur(fm,(0,0),1.5)[...,None]
        apply.fb=fb*(1-fm)+prof[:,None,:]*fm
    ys,xs=slice(498,614),slice(245,1097)
    m3=(np.abs(img[ys,xs]-ref[ys,xs]).mean(2)<22).astype(np.float32); m3=cv2.GaussianBlur(cv2.erode(m3,np.ones((5,5),np.uint8)),(0,0),2)[...,None]
    out[ys,xs]=img[ys,xs]*(1-m3)+apply.fb*m3
    return out
if __name__=='__main__':
    ref=cv2.imread('../seg/s1/0020.jpg')[...,::-1].astype(np.float32)
    o=apply(ref,ref); Image.fromarray(np.clip(o,0,255).astype(np.uint8)).resize((585,1266)).save('chk/tgfake.jpg')
