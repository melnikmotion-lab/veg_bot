import subprocess
src = open('pd2.py').read(); src = src[:src.index('T = {}')]
exec(src)
li = lambda n, t: '<div style="margin-top:22px"><b style="font:900 32px UB;color:#f17aa5">%s.</b> %s</div>' % (n, t)
x = ('<style>body{background:#fdf0f4;background-image:linear-gradient(#f2c4d4 2px,transparent 2px),linear-gradient(90deg,#f2c4d4 2px,transparent 2px);background-size:60px 60px}</style>'
 '<div class="h" style="left:90px;top:110px;font-size:80px">«Идеальный» —<br>это просто<br>название?</div>'
 '<div class="h" style="left:90px;top:420px;font-size:92px"><span class="mk" style="color:#1a1014">Нет.</span></div>'
 '<img class="box" src="ch_cal.webp" style="left:710px;top:190px;width:320px;transform:rotate(6deg)">'
 '<div class="paper" style="left:60px;top:580px;width:960px;height:640px;transform:rotate(-1deg)"></div>'
 '<div class="tape" style="left:440px;top:558px;transform:rotate(-3deg)"></div>'
 '<div class="m" style="left:100px;top:615px;width:880px;font-size:28px;line-height:1.35;transform:rotate(-1deg)">'
 '<b style="font:900 34px UB;color:#1a1014">Он действительно удобнее большинства планеров:</b>'
 + li(1, 'вы сами собираете его, добавляя только те виджеты, которые нужны вам: чтение, вода, спорт, сон, женский цикл, одно главное дело, расписание дня, задачи без времени, для себя, заметки, эмоции дня, джапа')
 + li(2, 'можно установить постоянное расписание, чтобы не записывать каждый раз одно и то же')
 + li(3, 'в один клик можно перенести не сделанное дело на любой другой день')
 + li(4, 'в конце месяца видно статистику, а также ваше эмоциональное состояние в течение месяца, если вы заполняете эмоциональную шкалу каждый день')
 + '</div><div class="star" style="left:560px;top:120px;font-size:30px">✦</div>' + TAG + ARROW)
open('np2b.html', 'w').write(HEAD + x + '</body></html>')
subprocess.run(['node', 'shot.js', 'np2b'])
