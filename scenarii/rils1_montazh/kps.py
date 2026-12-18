import os
os.environ['KADRY']='0'
exec(open('otr2.py').read().split('DUR=10')[0])
exec(open('split.py').read())
import sys
TS=[float(x) for x in sys.argv[1].split(',')]; out=[]
for t in TS:
    fi=int(round(t*FPS))
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(fi/FPS),'-i','r1.mov','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    fr=np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(np.float32)
    cv=split(fr,mask(fi),t) if 16.6<=t<21.1 else room(fr,mask(fi),t)
    s_=cur_sub(t)
    if s_: subtitle(cv,s_,SUBR)
    out.append(Image.fromarray(np.clip(cv,0,255).astype(np.uint8)[:,97:983]))
for i,im in enumerate(out): im.save(f'spl_k{i+1}.jpg',quality=90)
c=Image.new('RGB',(222*len(out)+10*len(out),480),'white')
for i,im in enumerate(out): c.paste(im.resize((222,480)),(i*232,0))
c.save('spl_kadry_s.jpg',quality=85); print('ok')
