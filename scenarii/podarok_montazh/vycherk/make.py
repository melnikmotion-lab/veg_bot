import re,json
L=[l for l in open('../ves_tekst_16-12.md') if re.match(r'\d+\. ',l)]
out=[]
for l in L:
    n,rest=l.split('. ',1); mark=rest[0]; t=rest[1:].strip()
    # segments: (text, included)
    segs=[]
    if mark=='🔸':
        for i,p in enumerate(re.split(r'\*\*',t)):
            if p.strip(): segs.append((p.strip(),i%2==1))
    else: segs=[(t,mark=='✅')]
    ph=[]
    for s,inc in segs:
        parts=re.findall(r'[^,.?!…]+[,.?!…]*',s)
        buf=''
        for p in parts:
            buf=(buf+' '+p.strip()).strip()
            if len(buf.split())>=4 or p is parts[-1]:
                ph.append([buf,inc]); buf=''
        if buf: ph.append([buf,inc])
    out.append({'n':int(n),'p':ph})
html=open('tpl.html').read().replace('__DATA__',json.dumps(out,ensure_ascii=False))
open('index.html','w').write(html)
print(sum(len(o['p']) for o in out))
