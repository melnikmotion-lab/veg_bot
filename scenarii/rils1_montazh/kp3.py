import os
os.environ['KADRY']='0'
exec(open('otr2.py').read().split('DUR=10')[0])
exec(open('st3.py').read())
TS=[12.2,13.1,14.6]; out=[]
for t in TS:
    fi=int(round(t*FPS))
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(fi/FPS),'-i','r1.mov','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    fr=np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(np.float32)
    cv=room(fr,mask(fi),t); put_st3(cv,t)
    s_=cur_sub(t)
    if s_: subtitle(cv,s_,SUBR)
    out.append(Image.fromarray(np.clip(cv,0,255).astype(np.uint8)[:,97:983]))
for i,im in enumerate(out): im.save(f'st3_k{i+1}.jpg',quality=90)
c=Image.new('RGB',(443*3+20,960),'white')
for i,im in enumerate(out): c.paste(im.resize((443,960)),(i*453,0))
c.save('st3_kadry.jpg',quality=88); print('ok')
