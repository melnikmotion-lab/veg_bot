import os
os.environ['KADRY']='0'
exec(open('svk.py').read())
TSEQ=[(0.0,['не']),(0.42,['не знаете']),(0.82,['не знаете','что']),(1.0,['не знаете','что подарить']),(1.4,['подруге']),(1.88,['Новый год?'])]
def cur_t(t):
    r=None
    for a,l in TSEQ:
        if t>=a: r=l
    return r if t<2.94 else None
DUR=10; N=int(DUR*FPS)
vid=subprocess.Popen(['ffmpeg','-v','error','-i','r1.mov','-frames:v',str(N),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
     '-vf','crop=886:1920:97:0','-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','v_otr2.mp4'],stdin=subprocess.PIPE)
for fi in range(N):
    t=fi/FPS
    raw=vid.stdout.read(W*H*3)
    if len(raw)<W*H*3: break
    fr=np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(np.float32)
    cv=room(fr,mask(fi),t)
    put_sv(cv,t)
    if 4.86<=t<5.95:
        q1=min(1,(t-4.86)/0.25); q2=min(1,max(0,(t-5.20)/0.22))
        ov=np.zeros((H,W),np.float32); x0,y0_,x1,y1_=610,195,875,495
        cv2.line(ov,(x0,y0_),(int(x0+(x1-x0)*q1),int(y0_+(y1_-y0_)*q1)),1.0,18,cv2.LINE_AA)
        if q2>0: cv2.line(ov,(x1,y0_),(int(x1+(x0-x1)*q2),int(y0_+(y1_-y0_)*q2)),1.0,18,cv2.LINE_AA)
        ov=cv2.GaussianBlur(ov,(0,0),1.2); cv[:]=cv*(1-ov[...,None])+np.float32([220,30,50])*ov[...,None]
    l=cur_t(t)
    if l: neon(cv,l)
    s_=cur_sub(t)
    if s_ and t>=2.94: subtitle(cv,s_,SUBR)
    enc.stdin.write(np.clip(cv,0,255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); print('ok')
