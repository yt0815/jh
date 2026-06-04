# -*- coding: utf-8 -*-
from docx import Document
import sys
sys.stdout.reconfigure(encoding='utf-8')
doc = Document(r"D:\桌面\帮写论文\thesis_4_3_revised.docx")
for idx in [2,11,13,15]:
    print('\nTABLE', idx)
    table = doc.tables[idx]
    for r in table.rows:
        vals = [c.text.strip().replace('\n',' ') for c in r.cells]
        print(' | '.join(vals))
