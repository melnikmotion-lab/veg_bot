import os
src=open('prev3.py').read().split("def title(cv,t): pass")[0]
exec(src)
def title(cv,t): pass
TSEQ=[(0.0,['не']),(0.42,['не знаете']),(0.82,['не знаете','что']),(1.0,['не знаете','что подарить']),(1.4,['подруге']),(1.88,['Новый год?'])]
def cur_t(t):
    r=None
    for a,l in TSEQ:
        if t>=a: r=l
    return r if t<2.94 else None
DUR=float(os.environ.get('DUR','10')); N=int(DUR*FPS); OUT='otryvok.mp4'
vid=subprocess.Popen(['ffmpeg','-v','error','-i','r1.mov','-frames:v',str(N),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
     '-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','v_'+OUT],stdin=subprocess.PIPE)
for fi in range(N):
    t=fi/FPS
    raw=vid.stdout.read(W*H*3)
    if len(raw)<W*H*3: break
    fr=np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(np.float32)
    if t<TT: cv=room(fr,mask(fi),t); suby=SUBR
    else: cv,suby=page(fr,t)
    l=cur_t(t)
    if l: neon(cv,l)
    s_=cur_sub(t)
    if s_ and t>=2.94: subtitle(cv,s_,int(suby))
    enc.stdin.write(np.clip(cv,0,255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait()
subprocess.run(['ffmpeg','-v','error','-y','-i','v_'+OUT,'-t',str(DUR),'-i','r1.mov','-map','0:v','-map','1:a','-vf','crop=886:1920:97:0','-c:v','libx264','-crf','20','-c:a','aac','-b:a','160k','-shortest',OUT])
print('ok')
