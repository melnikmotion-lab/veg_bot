"""Раздел «Храмы в разных странах»: убрать адреса и служебную пометку, наложить новый список.
python3 strip.py <исходный.pdf> <telefon|kompyuter> <выход.pdf>
Работает только с текстом страницы (группа с обрезкой по полям); фон, лотос и номер страницы не трогает.
"""
import sys, json, re, io
import pikepdf, pypdf

src, v, dst = sys.argv[1:4]
K = 0.32  # единицы внутренней группы (1/0.24 pt) -> px (0.75 pt)
ov = json.load(open(f'overlay_{v}.json'))

if v == 'telefon':
    # индекс страницы: (вырезать от px, до px, сдвиг вверх px, страница накладки)
    plan = {37: (512, 1e9, 0, 0), 38: (0, 1e9, 0, 1), 39: (0, 244.0, 244.6 - 56.6, None)}
else:
    fest_top = 536.2 * 4 / 3            # верх «ФЕСТИВАЛИ» на с. 26, px
    new_top = ov['bottoms'][1] + 36 + 2.6
    plan = {24: (676, 1e9, 0, 0), 25: (0, fest_top - 1, fest_top - new_top, 1)}

pdf = pikepdf.open(src)
for idx, (cut_from, cut_to, shift, _) in plan.items():
    pg = pdf.pages[idx]
    ops = list(pikepdf.parse_content_stream(pg))
    out = []
    depth = 0; in_content = False; content_depth = None
    off = 0.0           # смещение текстовой системы координат (px)
    i = 0
    def yflag(y):
        if cut_from <= y < cut_to: return 'cut'
        return 'shift' if y >= cut_to else 'keep'
    while i < len(ops):
        a, op = ops[i]; o = str(op)
        if o == 'q':
            depth += 1
        elif o == 'Q':
            if in_content and depth == content_depth: in_content = False
            depth -= 1
        elif o == 're' and not in_content and float(a[0]) > 0 and depth == 1:
            in_content = True; content_depth = depth
        if in_content and o == 'cm' and float(a[0]) == 3.125:
            off = -float(a[5]) / 3.125
        if in_content and o == 'BT':
            j = i
            while str(ops[j][1]) != 'ET': j += 1
            blk = ops[i:j + 1]
            tm = next(x for x in blk if str(x[1]) == 'Tm')
            f = yflag(float(tm[0][5]) - off)
            if f != 'cut':
                for x in blk:
                    if f == 'shift' and str(x[1]) == 'Tm':
                        aa = list(x[0]); aa[5] = float(aa[5]) - shift
                        out.append((aa, x[1]))
                    else:
                        out.append(x)
            i = j + 1; continue
        if in_content and o == 'm':
            j = i
            while str(ops[j][1]) not in ('f', 'f*', 'S', 'n'): j += 1
            blk = ops[i:j + 1]
            f = yflag(float(a[1]) - off)
            if f != 'cut':
                for x in blk:
                    aa = list(x[0])
                    if f == 'shift' and str(x[1]) in ('m', 'l', 'c'):
                        for k in range(1, len(aa), 2): aa[k] = float(aa[k]) - shift
                    out.append((aa, x[1]))
            i = j + 1; continue
        if in_content and o == 'q' and str(ops[i + 1][1]) == 'cm' and float(ops[i + 1][0][0]) == 1:
            # картинка внутри текста (рамка пометки и т.п.)
            j = i; d = 0
            while True:
                s = str(ops[j][1]); d += (s == 'q') - (s == 'Q')
                if d == 0: break
                j += 1
            blk = ops[i:j + 1]
            y = float(ops[i + 1][0][5]) * K
            f = yflag(y)
            depth -= 1  # q этого блока уже учтён выше; блок сбалансирован
            if f != 'cut':
                for x in blk:
                    if f == 'shift' and str(x[1]) == 'cm' and x is blk[1]:
                        aa = list(x[0]); aa[5] = float(aa[5]) - shift / K
                        out.append((aa, x[1]))
                    else:
                        out.append(x)
            i = j + 1; continue
        out.append((a, op))
        i += 1
    pg.Contents = pdf.make_stream(pikepdf.unparse_content_stream(out))

buf = io.BytesIO(); pdf.save(buf); buf.seek(0)
r = pypdf.PdfReader(buf); w = pypdf.PdfWriter(clone_from=r)
ovr = pypdf.PdfReader(f'overlay_{v}.pdf')
for idx, (_, _, _, opage) in plan.items():
    if opage is None: continue
    po = ovr.pages[opage]
    tp = w.pages[idx]
    sx = float(tp.mediabox.width) / float(po.mediabox.width)
    sy = float(tp.mediabox.height) / float(po.mediabox.height)
    tp.merge_transformed_page(po, pypdf.Transformation().scale(sx, sy))
w.compress_identical_objects()
w.write(dst)
print('ok', dst)
