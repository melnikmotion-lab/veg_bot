import json,subprocess
ev=json.load(open('papa/events.json'))
ts=[max(0,e['i']/30-0.28) for e in ev]
inp=['-i','papa/src/papa.mp4']; fl=[]
for k,t in enumerate(ts):
    inp+=['-i','papa/whoosh.wav']; fl.append(f"[{k+1}:a]aresample=44100,volume=-28dB,adelay={int(t*1000)}|{int(t*1000)}[w{k}]")
fl.append('[0:a]'+''.join(f'[w{k}]' for k in range(len(ts)))+f"amix=inputs={len(ts)+1}:normalize=0:duration=first[a]")
subprocess.run(['ffmpeg','-v','error','-y']+inp+['-filter_complex',';'.join(fl),'-map','[a]','-c:a','aac','-b:a','192k','papa/mix.m4a'],check=True)
