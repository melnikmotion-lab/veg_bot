import subprocess
src = open('pd2.py').read(); src = src[:src.index('T = {}')]
exec(src)
li = lambda n, t: '<div style="margin-top:30px"><b style="font:900 32px UB;color:#f17aa5">%s.</b> %s</div>' % (n, t)
x = ('<style>body{background:#fdf0f4;background-image:linear-gradient(#f2c4d4 2px,transparent 2px),linear-gradient(90deg,#f2c4d4 2px,transparent 2px);background-size:60px 60px}</style>'
 '<div class="h" style="left:90px;top:110px;font-size:66px">Почему наш<br>онлайн-дневник<br><span class="mk" style="color:#1a1014">лучше</span><br>бумажного?</div>'
 '<img class="box" src="dnev_box.webp" style="left:820px;top:300px;width:200px;transform:rotate(7deg)">'
 '<div class="paper" style="left:60px;top:590px;width:960px;height:540px;transform:rotate(-1deg)"></div>'
 '<div class="tape" style="left:440px;top:568px;transform:rotate(-3deg)"></div>'
 '<div class="m" style="left:100px;top:620px;width:880px;font-size:33px;line-height:1.35;transform:rotate(-1deg)">'
 + li(1, 'есть поиск по датам и словам')
 + li(2, 'дата ставится автоматически')
 + li(3, 'можно писать бесконечно, листы не закончатся, весь год будет собран в одном месте')
 + li(4, 'в конце года можно скачать записи в PDF и хранить на жёстком диске')
 + '</div><div class="star" style="left:690px;top:110px;font-size:30px">✦</div>' + TAG + ARROW)
open('nd2b.html', 'w').write(HEAD + x + '</body></html>')
subprocess.run(['node', 'shot.js', 'nd2b'])
