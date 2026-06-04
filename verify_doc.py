# -*- coding: utf-8 -*-
from docx import Document

doc = Document(r"D:\桌面\帮写论文\thesis_4_3_revised.docx")
for i in [232,233,234,235,236,238,239,240,241,242]:
    print(i, doc.paragraphs[i].text)
