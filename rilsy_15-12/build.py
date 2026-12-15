# Монтаж рилса из исходников Лилы. python3 build.py edl.json out.mp4
import json,sys,subprocess,re,os
SRC='/tmp/claude-0/s/947371704263/scratchpad/src/'
edl=json.load(open(sys.argv[1])); OUT=sys.argv[2]; W=os.path.dirname(os.path.abspath(OUT))+'/tmp_'+os.path.basename(OUT)[:-4]
os.makedirs(W,exist_ok=True)
words={}; sil={}
def getwords(n):
  if n not in words:
    words[n]=[w for s in json.load(open(SRC+n+'.json'))['segments'] for w in s.get('words',[])]
  return words[n]
def getsil(n):
  if n not in sil:
    r=subprocess.run(['ffmpeg','-hide_banner','-i',SRC+n+'.wav','-af','silencedetect=noise=-38dB:d=0.32','-f','null','-'],capture_output=True,text=True).stderr
    st=[float(x) for x in re.findall(r'silence_start: ([\d.]+)',r)]; en=[float(x) for x in re.findall(r'silence_end: ([\d.]+)',r)]
    sil[n]=list(zip(st,en))
  return sil[n]
PAD=0.10
pieces=[]   # (src,a,b)
subs=[]     # (t0,t1,text)
inserts=[]  # (t0,t1,v1start)
T=0.0
for seg in edl:
  n,a,b=seg['src'],seg['a'],seg['b']
  keep=[[a,b]]
  for s,e in getsil(n):
    if e-s<0.32: continue
    s2,e2=s+PAD,e-PAD
    new=[]
    for x,y in keep:
      if e2<=x or s2>=y: new.append([x,y]); continue
      if s2>x: new.append([x,s2])
      if e2<y: new.append([e2,y])
    keep=[k for k in new if k[1]-k[0]>0.08]
  def mapt(t):
    acc=T
    for x,y in keep:
      if t<x: return acc
      if t<=y: return acc+(t-x)
      acc+=y-x
    return acc
  seg_t0=T
  # субтитры: слова Whisper в отрезке, исправления из edl
  ws=[w for w in getwords(n) if a-0.05<=w['start']<b]
  toks=[w['word'].strip() for w in ws]
  fix=seg.get('fix',{})
  toks=[fix.get(t,t) for t in toks]
  if 'text' in seg:   # своя расшифровка, по словам совпадает с Whisper по числу
    tt=seg['text'].split()
    assert len(tt)==len(ws),(seg['text'],toks)
    toks=tt
  # слова через дефис («кто-то») склеить
  m_ws=[];m_t=[]
  for w,t in zip(ws,toks):
    if w['word'].strip().startswith('-') and m_ws and t!='-':
      m_t[-1]=m_t[-1]+t; m_ws[-1]=dict(m_ws[-1],end=w['end'])
    else: m_ws.append(w); m_t.append(t)
  ws,toks=m_ws,m_t
  chunk=[];cs=None
  hl=seg.get('hl',[])
  def flush(end):
    global chunk
    if chunk:
      subs.append((mapt(cs),end,' '.join(chunk)))
    chunk=[]
  for i,(w,t) in enumerate(zip(ws,toks)):
    if t=='-': continue
    if not chunk: cs=w['start']
    chunk.append(t)
    rest=len([x for x in toks[i+1:] if x!='-'])
    if (re.search(r'[.?!:]$',t) or (re.search(r',$',t) and len(chunk)>=3) or len(chunk)>=5) and (rest==0 or rest>=2 or re.search(r'[.?!]$',t)):
      nxt=mapt(ws[i+1]['start']) if i+1<len(ws) else None
      flush(nxt if nxt else mapt(w['end'])+0.25)
  if chunk: flush(mapt(ws[-1]['end'])+0.25)
  for x,y in keep: pieces.append((n,x,y)); T+=y-x
  if 'ins' in seg:
    d=seg.get('insdur',T-seg_t0); o=seg.get('insoff',0)
    inserts.append((seg_t0+o,min(T,seg_t0+o+d),seg['ins']))
# закрыть последний субтитр каждой фразы концом времени
# 1) говорящая голова
lst=[]
for i,(n,x,y) in enumerate(pieces):
  f=f'{W}/p{i:03d}.mp4'; lst.append(f)
  subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{x:.3f}','-i',SRC+n+'.mov','-t',f'{y-x:.3f}',
   '-vf','scale=1080:1920,fps=25,setsar=1','-af',f'aresample=48000,afade=t=in:d=0.02,afade=t=out:st={max(0,y-x-0.03):.3f}:d=0.03',
   '-c:v','libx264','-preset','veryfast','-crf','18','-c:a','pcm_s16le','-ac','1',f.replace('.mp4','.mov')],check=True)
open(W+'/list.txt','w').write(''.join(f"file '{f.replace('.mp4','.mov')}'\n" for f in lst))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',W+'/list.txt','-c','copy',W+'/head.mov'],check=True)
# 2) субтитры ASS (стиль Лилы: мелкий белый, строчные)
def ts(t): h=int(t//3600); m=int(t%3600//60); s=t%60; return f'{h}:{m:02d}:{s:05.2f}'
HL=set(re.sub(r'[^\wё-]','',w.lower()) for s in edl for w in s.get('hl',[]))
ass=['[Script Info]','ScriptType: v4.00+','PlayResX: 1080','PlayResY: 1920','',
'[V4+ Styles]','Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding',
'Style: s,Inter Medium,50,&H00FFFFFF,&H00FFFFFF,&H50000000,&H80000000,0,0,0,0,100,100,0,0,1,2.6,1,2,90,90,520,1','',
'[Events]','Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text']
for i,(t0,t1,tx) in enumerate(subs):
  t1=min(t1, subs[i+1][0]) if i+1<len(subs) else t1
  tx=tx.lower()
  tx=' '.join(('{\\c&HC9A0F7&}'+w+'{\\c&HFFFFFF&}') if re.sub(r'[^\wё-]','',w) in HL else w for w in tx.split())
  ass.append(f'Dialogue: 0,{ts(t0)},{ts(max(t1,t0+0.3))},s,,0,0,0,,{tx}')
open(W+'/s.ass','w').write('\n'.join(ass)+'\n')
# 3) вставки записи экрана + «вжух»
cmd=['ffmpeg','-v','error','-y','-i',W+'/head.mov']
fc=[];last='[0:v]'
for k,(t0,t1,vs) in enumerate(inserts):
  cmd+=['-ss',f'{vs:.2f}','-t',f'{t1-t0+0.5:.2f}','-i',SRC+'v1.mov']
  fc.append(f'[{k+1}:v]fps=25,scale=1080:-2,crop=1080:1920:0:(ih-1920)/2,setpts=PTS-STARTPTS+{t0:.3f}/TB,format=yuva420p,fade=in:st={t0:.3f}:d=0.15:alpha=1[i{k}]')
  fc.append(f'{last}[i{k}]overlay=0:0:enable=\'between(t,{t0:.3f},{t1:.3f})\':eof_action=pass[v{k}]'); last=f'[v{k}]'
fc.append(f'{last}ass={W}/s.ass[vo]')
# вжух: короткий шум с фильтром, тихо
nI=len(inserts)
cmd+=['-f','lavfi','-i','anoisesrc=c=pink:d=0.45:a=0.5,highpass=f=600,lowpass=f=5000,afade=t=in:d=0.18,afade=t=out:st=0.2:d=0.25,volume=0.12']
wi=nI+1
if nI:
  fc.append(f'[{wi}:a]asplit={nI}'+''.join(f'[w{k}]' for k in range(nI)))
  for k,(t0,t1,vs) in enumerate(inserts):
    fc.append(f'[w{k}]adelay={int(max(0,t0-0.15)*1000)}:all=1[wd{k}]')
  fc.append('[0:a]loudnorm=I=-15:TP=-1.5[va]')
  fc.append('[va]'+''.join(f'[wd{k}]' for k in range(nI))+f'amix=inputs={nI+1}:normalize=0:duration=first[ao]')
else: fc.append('[0:a]loudnorm=I=-15:TP=-1.5[ao]')
cmd+=['-filter_complex',';'.join(fc),'-map','[vo]','-map','[ao]','-c:v','libx264','-preset','medium','-crf','20','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-ar','48000','-movflags','+faststart',OUT]
subprocess.run(cmd,check=True)
print('длина',round(T,1),'с; кусков',len(pieces),'; вставок',nI)
json.dump({'subs':subs,'inserts':inserts},open(W+'/info.json','w'),ensure_ascii=False,indent=0)
