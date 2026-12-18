# 18.12 Лила: всё про работу приложения — на большом телефоне с её записями экрана, она в кружочке слева внизу, розовый фон
import sys; sys.argv=['phone2.py','0','0']
src=open('phone2.py').read().split("t,rt=float(ARG[0])")[0].replace('SB=174;','SB=SBV;'); SBV=174; exec(src)
SG='../seg/'
# (рилс t0, t1, папка, начало отрывка в записи, скорость, высота её строки состояния)
SEGS=[(25.94,28.38,'s1',11.6,1.0,174),   # «…тем, что она работает онлайн» — Телеграм, «Открыть», приложение
      (28.38,30.95,'s2',99.6,1.0,174),   # «в закрытую»
      (30.95,32.68,'s3',82.6,1.0,174),   # «в открытую» — её дубль без карт 18+
      (32.68,33.50,'s4',11.5,1.0,174),   # «Сохранено в «Мои расклады»»
      (33.50,34.82,'s5',115.6,1.15,174), # «Мои расклады»
      (34.82,36.96,'s6b',0.0,1.0,174),  # «первая неделя бесплатно» — страница с двумя колодами (запись a, 20 с)
      (36.96,40.5,'s7',14.0,1.0,150)]    # «всего 15 долларов» — «Купить колоду — $15» мигает
OFF={'s5':0.4,'s2':0.45}
P0,P1=25.94,39.14; TI,TO=0.35,0.3
_RC={}
def segimg(t):
    for a,b,d,r0,sp,sb in SEGS:
        if a<=t<b: break
    u=(t-a)*sp+OFF.get(d,0); n=len(os.listdir(SG+d)); i=min(n,max(1,int(round(u*30))+1))
    p=SG+d+'/%04d.jpg'%i
    if p not in _RC:
        if len(_RC)>8: _RC.clear()
        _RC[p]=cv2.imread(p)[...,::-1].astype(np.float32)
    img=_RC[p].copy()
    if d=='s7':   # кнопка «Купить колоду — $15» мигает: светлеет и чуть дышит
        k=0.5-0.5*math.cos(2*math.pi*(t-a)/0.6); x0,y0,x1,y1=255,2016,915,2148
        bt=img[y0:y1,x0:x1]; m=(bt.mean(2)<150).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),2)[...,None]
        img[y0:y1,x0:x1]=bt*(1-m*0.55*k)+np.float32([214,92,140])*m*0.55*k
        gl=np.zeros(img.shape[:2],np.float32); cv2.rectangle(gl,(x0+40,y0+20),(x1-40,y1-20),1,-1); gl=cv2.GaussianBlur(gl,(0,0),28)*0.45*k
        img[:]=img*(1-gl[...,None])+np.float32([255,150,190])*gl[...,None]
    return img,sb
def phone_scene(fr,t):
    global PY0
    img,sb=segimg(min(t,P1-0.01) if t<P1 else t)
    e=ease((t-P0)/TI) if t<P0+TI else (1-ease((t-P1)/TO) if t>=P1 else 1)
    py=PY0; PY0=int(py+(1-e)*1500)
    global SBV; SBV=sb
    cv=np.zeros((H,W,3),np.float32)+PBG2; phone_full(cv,img); PY0=py
    krug(cv,fr); return cv,e
_render0=render
def render(fr,fi,t):
    if t<P0 or t>=P1+TO: return _render0(fr,fi,t)
    cv,e=phone_scene(fr,t)
    if e<1:
        base=cards(fr,P0-0.001) if t<P1 else gift2(fr,m2(t),t)
        k=e if t<P1 else e
        cv=base*(1-k)+cv*k
    s_=cur_sub(t)
    if s_: subtitle(cv,s_,SUBR)
    return cv

if __name__=='__main__' and len(sys.argv)>1: pass
