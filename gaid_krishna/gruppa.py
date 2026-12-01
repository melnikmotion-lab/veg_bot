"""Кнопка «Группа для начинающих»: вместо заглушки — надпись и ссылка на группу (Лила 1.12).
python3 gruppa.py <pdf> <telefon|kompyuter> <выход.pdf>"""
import sys, io, subprocess, json
import pikepdf, pypdf
from pypdf.generic import DictionaryObject, NameObject, ArrayObject, FloatObject, NumberObject, TextStringObject

URL = "https://t.me/+M1yRBg9FZ782MjUy"
TEXT = "ОТКРЫТЬ"
src, v, dst = sys.argv[1:4]
idx = {"telefon": 44, "kompyuter": 28}[v]
W, H = {"telefon": (540, 960), "kompyuter": (794, 1123)}[v]

pdf = pikepdf.open(src); pg = pdf.pages[idx]
ops = list(pikepdf.parse_content_stream(pg))
# кнопка — тёмный прямоугольник, сразу за рамкой; надпись — золотой текст 11px
gold = None; btn = None
for i, (a, op) in enumerate(ops):
    if str(op) == 'rg' and [round(float(x), 3) for x in a] == [0.922, 0.808, 0.365]: gold = i; break
assert gold
tm_y = next(float(a[5]) for a, op in ops[gold:] if str(op) == 'Tm')
for i, (a, op) in enumerate(ops):
    if str(op) == 're' and str(ops[i + 1][1]) == 'f' and float(a[3]) < 60 and float(a[1]) < tm_y < float(a[1]) + float(a[3]):
        btn = [float(x) for x in a]
assert btn
out = []; i = 0
while i < len(ops):
    a, op = ops[i]
    if str(op) == 'BT':
        j = i
        while str(ops[j][1]) != 'ET': j += 1
        tm = next(x for x in ops[i:j] if str(x[1]) == 'Tm')
        if float(tm[0][5]) == tm_y: i = j + 1; continue
    out.append((a, op)); i += 1
pg.Contents = pdf.make_stream(pikepdf.unparse_content_stream(out))

# смещение группы: Tm в тех же координатах, что и кнопка; px страницы = local - off
off = None
for a, op in ops:
    if str(op) == 'cm' and float(a[0]) == 3.125 and float(a[5]) != 0: off = -float(a[5]) / 3.125
bx, by, bw, bh = btn[0], btn[1] - off, btn[2], btn[3]

html = f"""<!doctype html><html><head><meta charset=utf-8>
<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@700&display=block" rel="stylesheet">
<style>@page{{size:{W}px {H}px;margin:0}}html,body{{margin:0;background:transparent}}
div{{position:absolute;left:{bx}px;top:{by}px;width:{bw}px;height:{bh}px;display:flex;align-items:center;justify-content:center;
font:700 15px Montserrat;letter-spacing:2px;color:#FFFFFF;-webkit-print-color-adjust:exact;print-color-adjust:exact}}</style></head><body><div><svg width="22" height="22" viewBox="0 0 240 240" style="margin-right:10px;flex:none"><circle cx="120" cy="120" r="120" fill="#2AABEE"/><path fill="#FFFFFF" d="M54 118l118-46c6-2 11 1 9 10l-20 94c-1 7-6 8-11 5l-31-23-15 14c-2 2-3 3-6 3l2-32 58-52c3-2-1-4-4-2l-71 45-31-10c-7-2-7-7 2-6z"/></svg>{TEXT}</div></body></html>"""
open('gruppa.html', 'w').write(html)
subprocess.run(['node', '-e', f"""
const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();
await p.goto('file://'+process.cwd()+'/gruppa.html',{{waitUntil:'networkidle'}});await p.evaluate(()=>document.fonts.ready);
await p.pdf({{path:'gruppa_ov.pdf',width:'{W}px',height:'{H}px',printBackground:false}});await b.close()}})()"""], check=True)

buf = io.BytesIO(); pdf.save(buf); buf.seek(0)
w = pypdf.PdfWriter(clone_from=pypdf.PdfReader(buf))
tp = w.pages[idx]; po = pypdf.PdfReader('gruppa_ov.pdf').pages[0]
s = float(tp.mediabox.width) / float(po.mediabox.width)
tp.merge_transformed_page(po, pypdf.Transformation().scale(s, s))
k = float(tp.mediabox.width) / W; ph = float(tp.mediabox.height)
rect = [bx * k, ph - (by + bh) * k, (bx + bw) * k, ph - by * k]
annot = DictionaryObject({
    NameObject('/Type'): NameObject('/Annot'), NameObject('/Subtype'): NameObject('/Link'),
    NameObject('/Rect'): ArrayObject([FloatObject(x) for x in rect]),
    NameObject('/Border'): ArrayObject([NumberObject(0)] * 3),
    NameObject('/A'): DictionaryObject({NameObject('/S'): NameObject('/URI'), NameObject('/URI'): TextStringObject(URL)})})
ref = w._add_object(annot)
if '/Annots' in tp: tp['/Annots'].append(ref)
else: tp[NameObject('/Annots')] = ArrayObject([ref])
w.compress_identical_objects(); w.write(dst)
print('ok', dst, rect)
