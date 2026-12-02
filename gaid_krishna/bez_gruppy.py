"""1.12 Лила: убрать из гайда плашку «вместе / Группа для начинающих» с кнопкой «ОТКРЫТЬ» — сообщество пока не создаём.
python3 bez_gruppy.py <pdf> <telefon|kompyuter> <выход.pdf>"""
import sys, pikepdf
src, v, dst = sys.argv[1:4]
idx = {"telefon": 44, "kompyuter": 28}[v]
pdf = pikepdf.open(src); pg = pdf.pages[idx]
ops = list(pikepdf.parse_content_stream(pg)); O = [str(op) for a, op in ops]
num = lambda x: float(x)
# белая плашка: re + f, высота > 300
white = lambda j: any(O[k] == 'rg' and [num(x) for x in ops[k][0]] == [1, 1, 1] for k in range(j - 3, j))
w = next(i for i in range(len(ops) - 1) if O[i] == 're' and O[i+1] == 'f' and 300 < num(ops[i][0][3]) < 900 and white(i))
a = next(i for i in range(w, len(ops) - 1) if O[i] == 're' and O[i+1] == 'S') - 1      # gs перед рамкой
b = next(i for i in range(a, len(ops)) if O[i] == 'Q') - 1                              # ET перед Q
assert O[b] == 'ET' and O[a] == 'gs'
ov = next((i for i in range(b, len(ops) - 1) if O[i] == 'q' and O[i+1] == 'cm' and [num(x) for x in ops[i+1][0]] == [1, 0, 0, 1, 0, 0]), None)
drop = {w, w + 1} | set(range(a, b + 1)) | (set(range(ov, len(ops))) if ov is not None else set())
keep = [x for i, x in enumerate(ops) if i not in drop]
# баланс q/Q
d = sum(1 if str(op) == 'q' else -1 if str(op) == 'Q' else 0 for _, op in keep); assert d == 0, d
pg.Contents = pdf.make_stream(pikepdf.unparse_content_stream(keep))
if '/Annots' in pg: del pg['/Annots']
pdf.save(dst); print(v, 'убрано операций:', len(drop))
