# -*- coding: utf-8 -*-
from docx import Document
import sys
sys.stdout.reconfigure(encoding='utf-8')
doc = Document(r"D:\桌面\帮写论文\thesis_4_3_revised.docx")
for i in range(150, 170):
    t = doc.paragraphs[i].text.strip().replace('\xa0',' ')
    if t:
        print(i, t)
