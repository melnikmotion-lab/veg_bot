import subprocess,os,re
os.chdir(os.path.dirname(os.path.abspath(__file__))+'/..')
src=open('slides.py').read()
exec(src.split('S={}')[0])
T=[
 ('01. Откройте колоду','прямо в Телеграме, скачивать ничего не надо'),
 ('02. Выберите расклад','про отношения, работу, себя или свой вопрос'),
 ('03. Вытяните карты и ответьте на вопросы, которые даст вам приложение','запишите то, что чувствуете'),
 (None,'Далее приложение подытожит ваши карты, и вы увидите ответ на свой вопрос.'),
 (None,'Все ваши расклады сохраняются, к ним можно вернуться.'),
]
BG=('<style>body{background:#fbe6ee}</style>'
 '<div class="h" style="left:80px;top:100px;font-size:90px;line-height:1.02">Прямо в вашем<br>телефоне!</div>'
 '<div class="h" style="left:60px;top:330px;width:560px;text-align:center;font-size:46px;color:#e4608f;transform:rotate(-2deg)">Как это работает:</div>'
 '<div class="paper" style="left:60px;top:430px;width:560px;height:620px;transform:rotate(-2deg)"></div>'
 '<div class="tape" style="left:250px;top:410px;transform:rotate(-4deg)"></div>'
 '<div style="position:absolute;left:650px;top:330px;width:380px;height:822px;border-radius:58px;background:#1a1014;padding:12px;'
 'box-shadow:0 30px 50px rgba(90,30,55,.4);z-index:5;transform:rotate(3deg)"><div style="width:356px;height:798px;border-radius:46px;background:#00ff00"></div></div>'
 '<div class="star" style="left:960px;top:120px;font-size:34px">✦</div><div class="m" style="left:70px;top:1110px;width:560px;font-size:27px;line-height:1.4"><span class="mk">моя любимая часть</span> — то, что расклад можно сделать в любой момент, так как колоды находятся в телефоне</div>'
 +TAG.replace('bottom:40px','bottom:30px')+ARROW)
open('vbg.html','w').write(HEAD+BG+'</body></html>')
names=['vbg']
for i,(h,s) in enumerate(T):
    if h: body='<b style="font:900 38px UB;color:#1a1014">%s</b><br><br><span class="sl">//</span>%s'%(h,s)
    else: body='<span class="mk">%s</span>'%s
    html=(HEAD.replace('</style>','body{background:transparent!important}</style>')+
     '<div class="m" style="left:100px;top:500px;width:490px;font-size:31px;line-height:1.45;transform:rotate(-2deg)">'+body+'</div></body></html>')
    open('vt%d.html'%(i+1),'w').write(html); names.append('vt%d'%(i+1))
subprocess.run(['node','vid/shot2.js']+names)
