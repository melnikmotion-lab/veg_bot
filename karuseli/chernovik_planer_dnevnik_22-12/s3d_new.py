import subprocess
src=open('slides.py').read(); exec(src[:src.index("S={}")])
bg=open('vbg.html').read(); bg=bg[bg.index('<body>')+6:bg.index('</body>')].replace('background:#00ff00','background:#fff')
def step(t,s): return '<b style="font:900 38px UB;color:#1a1014">%s</b>'%t+('<br><br><span class="sl">//</span>%s'%s if s else '')
old='<span class="mk">моя любимая часть</span> — то, что расклад можно сделать в любой момент, так как колоды находятся в телефоне'
assert old in bg
body=bg.replace(old,'<span class="sl">//</span>работает на любом телефоне, где есть Телеграм')
texts=[step('01. Нажмите на кнопку «Открыть» в боте SHE',''),
       step('02. Дневник откроется прямо в Телеграме','скачивать ничего не надо'),
       step('03. Выберите шрифт, который вам нравится','')]
names=[]
for i,t in enumerate(texts):
    n='s3d%d'%(i+1); names.append(n)
    open(n+'.html','w').write(HEAD+body+'<div class="m" style="left:100px;top:500px;width:490px;font-size:31px;line-height:1.45;transform:rotate(-2deg)">%s</div></body></html>'%t)
subprocess.run(['node','shot.js']+names)
