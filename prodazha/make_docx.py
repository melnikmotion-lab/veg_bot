from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def shade(cell, hexcol):
    tcPr = cell._tc.get_or_add_tcPr()
    s = OxmlElement('w:shd'); s.set(qn('w:val'), 'clear'); s.set(qn('w:color'), 'auto'); s.set(qn('w:fill'), hexcol)
    tcPr.append(s)

COL = {'выставлен': 'FFF1A8', 'продано': 'C8EFC4', 'не выставлен': 'F7C2C2'}
# вещи: (фото, название, [(где, цена, статус), ...])
ITEMS = [
    ('1_mini.jpg', 'Экранник Huion Kamvas Pro 16 (2.5K), GT1602',
     [('Threads', '$300', 'выставлен'), ('Telegram, чат «Барахолка Батуми»', '$300', 'выставлен')]),
]

d = Document()
sec = d.sections[0]
sec.orientation = WD_ORIENT.LANDSCAPE
sec.page_width, sec.page_height = sec.page_height, sec.page_width
for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
    setattr(sec, m, Cm(1.6))
d.add_heading('Что продаём', level=1)
p = d.add_paragraph('Красный — есть, ещё не выставили.  Жёлтый — выставлен.  Зелёный — продано.')
p.runs[0].font.size = Pt(10)

t = d.add_table(rows=1, cols=5)
t.style = 'Table Grid'
for c, h in zip(t.rows[0].cells, ['Фото', 'Вещь', 'Где выставили', 'Цена', 'Статус']):
    c.text = ''
    r = c.paragraphs[0].add_run(h); r.bold = True; r.font.color.rgb = RGBColor(255, 255, 255)
    shade(c, '3A3A3A')
for photo, name, rows in ITEMS:
    first = None
    for i, (where, price, status) in enumerate(rows):
        cells = t.add_row().cells
        for c, v in zip(cells[2:], (where, price, status)):
            c.text = v
        for c in cells:
            shade(c, COL[status])
        if i == 0:
            first = cells
    top, bot = t.rows[-len(rows)], t.rows[-1]
    a = top.cells[0].merge(bot.cells[0]); b = top.cells[1].merge(bot.cells[1])
    a.text = ''; a.paragraphs[0].add_run().add_picture(photo, width=Cm(3))
    b.text = name
widths = [Cm(3.4), Cm(8), Cm(7), Cm(2.5), Cm(3.5)]
t.autofit = False
for col, w in zip(t.columns, widths):
    col.width = w
for row in t.rows:
    for c, w in zip(row.cells, widths):
        c.width = w
d.save('Prodazha.docx')
