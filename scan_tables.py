# -*- coding: utf-8 -*-
from docx import Document
import sys
sys.stdout.reconfigure(encoding='utf-8')
doc = Document(r"D:\桌面\帮写论文\thesis_4_3_revised.docx")
print('tables', len(doc.tables))
for idx, table in enumerate(doc.tables[:20]):
    vals = []
    for r in table.rows[:3]:
        vals.append(' | '.join(c.text.strip().replace('\n',' ') for c in r.cells[:6]))
    print('TABLE', idx, '::', ' || '.join(vals))
