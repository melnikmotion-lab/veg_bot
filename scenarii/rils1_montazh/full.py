# 18.12: весь ролик заново из исходника за один проход (без многократного пересжатия) — кадр почти без потерь
import sys; sys.argv=['r40.py']; exec(open('ph40.py').read())
import numpy as np, subprocess
CHK=int(os.environ.get('CHK','0')); NCH=int(os.environ.get('NCH','1'))
N=int(END*FPS); a=CHK*N//NCH; b=(CHK+1)*N//NCH
vid=subprocess.Popen(['ffmpeg','-v','error','-ss',str(a/FPS),'-i','r1.mov','-frames:v',str(b-a),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-nostdin','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','886x1920','-r',str(FPS),'-i','-',
   '-c:v','libx264','-crf','6','-preset','fast','-pix_fmt','yuv420p','full_%d.mp4'%CHK],stdin=subprocess.PIPE)
for fi in range(a,b):
    raw=vid.stdout.read(W*H*3)
    if len(raw)<W*H*3: raw=last
    last=raw
    fr=np.frombuffer(raw,np.uint8).reshape(H,W,3).astype(np.float32)
    enc.stdin.write(np.clip(render(fr,fi,fi/FPS),0,255).astype(np.uint8)[:,97:983].copy().tobytes())
    if fi%60==0: print(CHK,fi,flush=True)
enc.stdin.close(); enc.wait(); print('done',CHK)
