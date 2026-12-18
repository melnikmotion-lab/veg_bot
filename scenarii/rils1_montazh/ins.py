# 18.12 Лила: после «всего 15 долларов» — её голос «А купить их можно в несколько кликов по ссылке в шапке профиля»
# и на телефоне шапка профиля, ссылка мигает. Вставка 3,9 с в 39,14; всё дальше сдвигается.
import sys; MODE=sys.argv[1] if len(sys.argv)>1 else 'test'; exec(open('ph40.py').read())
T_IN=39.14; G0,G1=2.9,6.8; D=G1-G0
PROF=cv2.imread('../../../../../../../home/user/veg_bot/scenarii/rils1_montazh/shapka_profilya.png') if False else cv2.imread('/home/user/veg_bot/scenarii/rils1_montazh/shapka_profilya.png')[...,::-1].astype(np.float32)
PROF[975:1120]=PROF[960,600]          # строку «Подписаны: …» (чужой ник) убираем
LINK=(28,784,532,856)                  # ссылка t.me/she_cards_bot в шапке
SUBS=[(0.0,'а купить их можно'),(3.84-G0,'в несколько кликов'),(4.98-G0,'по ссылке'),(5.68-G0,'в шапке профиля')]
def prof_img(u):
    img=PROF.copy()
    if True:   # Лила 18.12: ссылка горит сразу, как только показан снимок
        k=0.5-0.5*math.cos(2*math.pi*u/0.6)
        x0,y0,x1,y1=LINK; gl=np.zeros(img.shape[:2],np.float32)
        cv2.rectangle(gl,(x0+30,y0+15),(x1-30,y1-15),1,-1); gl=cv2.GaussianBlur(gl,(0,0),22)*(0.35+0.4*k)
        img[:]=img*(1-gl[...,None])+np.float32([255,140,185])*gl[...,None]
        r=np.zeros(img.shape[:2],np.float32); cv2.rectangle(r,(x0,y0),(x1,y1),1,7,cv2.LINE_AA)
        r=cv2.GaussianBlur(r,(0,0),1.5)*(0.6+0.4*k); img[:]=img*(1-r[...,None])+np.float32([214,60,120])*r[...,None]
    import strelki; strelki.apply(img,u)   # Лила 18.12: стикеры-стрелочки к ссылке
    return img
PRICE=segimg(T_IN-0.02)[0]
def screen(u):
    p=ease(min(1,max(0,u/0.45)))      # шапка профиля въезжает справа, как переход в Инстаграме
    if p>=1: return prof_img(u)
    a=PRICE; b=prof_img(u); sh=int(1170*p)
    o=np.empty_like(a); o[:,:1170-sh]=a[:,sh:]*(1-0.25*p); o[:,1170-sh:]=b[:,:sh]; return o
# 18.12 Лила: «инста из телефона увеличилась на весь экран» — после въезда телефон растёт, экран заполняет кадр
Z0,Z1=0.20,0.90   # Лила 18.12: без остановки между въездом и увеличением — одно плавное движение
FX0,FW=97,886; FH_=int(round(FW*2532/1170))
def flat(u):
    img=prof_img(u); img[:174]=img[8,585]
    cv=np.zeros((H,W,3),np.float32)+np.float32(img[300,1160])
    cv[1:1+FH_,FX0:FX0+FW]=cv2.resize(img,(FW,FH_),interpolation=cv2.INTER_AREA)[:H-1]; return cv
def ins_frame(fr_last,u,with_krug=True):
    global SBV; SBV=174
    if u>=Z1:
        cv=flat(u)
    else:
        cv=np.zeros((H,W,3),np.float32)+PBG2; phone_full(cv,screen(u))
        if u>Z0:
            p=eio((u-Z0)/(Z1-Z0)); b=int(PSW*0.045); sc=1+(FW/PSW-1)*p
            sx,sy=PX0+b,PY0+b; tx=sx+(FX0-sx)*p; ty=sy+(1-sy)*p
            M=np.float32([[sc,0,tx-sx*sc],[0,sc,ty-sy*sc]])
            cv=cv2.warpAffine(cv,M,(W,H),borderMode=cv2.BORDER_REPLICATE)
            k=max(0,(p-0.94)/0.06); cv=cv*(1-k)+flat(u)*k   # смена на плоский экран — только когда размеры уже совпали
    ko=1-min(1,u/0.3)
    if ko>0:
        c2=cv.copy(); krug(c2,fr_last); cv=cv*(1-ko)+c2*ko
    s=[x for x in SUBS if x[0]<=u][-1][1]; subtitle(cv,s,SUBR); return cv
# выход из телефона (39.14–39.44 исходного): экран — шапка профиля, без кружка
def exit_frame(fr,fi,t):
    global SBV, PY0
    e=1-ease((t-P1)/TO); cv=flat(D)
    base=gift2(fr,m2(t),t); cv=base*(1-e)+cv*e
    s_=cur_sub(t)
    if s_: subtitle(cv,s_,SUBR)
    return cv
def srcfr(t):
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i','r1.mov','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(np.float32)
FRL=srcfr(T_IN-0.04)
if MODE=='test':
    from PIL import ImageDraw
    out=[]
    for u in (0.3,0.6,0.8,1.0,2.3,2.6,3.5):
        out.append(np.clip(ins_frame(FRL,u),0,255).astype(np.uint8)[:,97:983])
    for t in (39.2,39.35):
        fi=int(round(t*30)); out.append(np.clip(exit_frame(srcfr(fi/30),fi,t),0,255).astype(np.uint8)[:,97:983])
    c=Image.new('RGB',(232*len(out),500),'white')
    for i,o in enumerate(out):
        im=Image.fromarray(o); d=ImageDraw.Draw(im); d.rectangle((767,797,885,1660),outline=(255,0,0),width=4); d.rectangle((38,1536,556,1690),outline=(0,0,255),width=4)
        c.paste(im.resize((222,480)),(i*232,20))
    c.save('chk/ins_t.jpg',quality=85); Image.fromarray(out[5]).save('ins_k.jpg',quality=90); print('ok')
if MODE=='video':
    NI=int(round(D*30)); T30=int(round(T_IN*30)); TX=int(round((P1+TO)*30))+1
    old=subprocess.Popen(['ffmpeg','-v','error','-i',os.environ.get('VIN','v_bak_pre_ins.mp4'),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    enc=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','886x1920','-r','30','-i','-','-c:v','libx264','-crf','6','-preset','fast','-pix_fmt','yuv420p','v_ins.mp4'],stdin=subprocess.PIPE)
    fi=0
    while True:
        o=old.stdout.read(886*1920*3)
        if len(o)<886*1920*3: break
        if fi==T30:
            for k in range(NI):
                enc.stdin.write(np.clip(ins_frame(FRL,k/30),0,255).astype(np.uint8)[:,97:983].copy().tobytes())
        if T30<=fi<TX:
            o=np.clip(exit_frame(srcfr(fi/30),fi,fi/30),0,255).astype(np.uint8)[:,97:983].copy().tobytes()
        enc.stdin.write(o); fi+=1
    enc.stdin.close(); enc.wait()
    a=np.fromfile('a40_bak.f32',np.float32).reshape(-1,2)
    g=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(G0),'-t',str(D),'-i','../golos/g.wav','-f','f32le','-ar','48000','-ac','1','-'],capture_output=True).stdout,np.float32)
    ref=a[int(34.8*48000):int(38.8*48000)].mean(1); act=lambda x: np.sqrt((x[np.abs(x)>0.01]**2).mean())
    g=g*(act(ref)/act(g)); n=int(round(NI/30*48000)); g=np.pad(g,(0,max(0,n-len(g))))[:n]
    f=np.minimum(1,np.minimum(np.arange(n),n-1-np.arange(n))/480)   # 10 мс края
    g=(g*f)[:,None].repeat(2,1); cut=int(T30/30*48000)
    out=np.concatenate([a[:cut],g,a[cut:]]).astype(np.float32); out.tofile('a44.f32')
    subprocess.run(['ffmpeg','-v','error','-y','-i','v_ins.mp4','-f','f32le','-ar','48000','-ac','2','-i','a44.f32','-c:v','libx264','-crf','14','-preset','slow','-pix_fmt','yuv420p','-movflags','+faststart','-c:a','aac','-b:a','192k','-shortest','rils1_0-44.mp4'])
    print('gain',act(ref)/act(g[:,0]) if False else 'ok', len(out)/48000)
