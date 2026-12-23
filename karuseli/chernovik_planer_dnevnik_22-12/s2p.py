import subprocess, re
src=open('slides.py').read(); exec(src[:src.index("S={}")])
bg=open('vbg.html').read(); bg=bg[bg.index('<body>')+6:bg.index('</body>')].replace('background:#00ff00','background:#fff')
bg=re.sub(r'<div class="h" style="left:80px;top:100px;font-size:90px;line-height:1.02">.*?</div>',
  '<div class="h" style="left:70px;top:90px;font-size:62px;line-height:1.05">«Идеальный» — это<br>просто название?</div>', bg, flags=re.S)
bg=re.sub(r'<div class="h" style="left:60px;top:330px[^"]*">.*?</div>',
  '<div class="h" style="left:70px;top:250px;font-size:80px"><span class="mk" style="color:#1a1014">Нет.</span></div>', bg, flags=re.S)
bg=re.sub(r'<div class="m" style="left:70px;top:1110px.*?</div>', '', bg, flags=re.S)
bg=bg.replace('left:650px;top:330px','left:650px;top:300px').replace('top:120px;font-size:34px','top:250px;font-size:34px')
I=['вы сами собираете его, добавляя только те виджеты, которые нужны вам:',
   'можно установить постоянное расписание, чтобы не записывать каждый раз одно и то же',
   'в один клик можно перенести не сделанное дело на любой другой день',
   'в конце месяца видно статистику, а также ваше эмоциональное состояние в течение месяца, если вы заполняете эмоциональную шкалу каждый день']
ARW='<svg style="position:absolute;left:0;top:0" width="1080" height="1350"><path d="M250 850 C 330 960, 520 950, 620 790" fill="none" stroke="#f17aa5" stroke-width="9" stroke-linecap="round"/><path d="M572 806 L 624 782 L 628 840" fill="none" stroke="#f17aa5" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg>'
names=[]
for i,t in enumerate(I):
    n='s2p%d'%(i+1); names.append(n)
    open(n+'.html','w').write(HEAD+bg+'<div class="m" style="left:100px;top:480px;width:490px;font-size:29px;line-height:1.4;transform:rotate(-2deg)">'
     '<b style="font:900 32px UB;color:#1a1014">Он действительно удобнее большинства планеров:</b><br><br>'
     '<b style="font:900 44px UB;color:#f17aa5">%d.</b> %s</div>'%(i+1,t)+(ARW if i==0 else '')+'</body></html>')
subprocess.run(['node','shot.js']+names)
