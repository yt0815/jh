# -*- coding: utf-8 -*-
from docx import Document

doc = Document(r"D:\桌面\帮写论文\thesis_4_3_revised.docx")
keywords = ['管理员', '作者', '读者', '用户', '需求分析', '数据库表设计', '表4-', '关系模型设计', '角色']
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if t and any(k in t for k in keywords):
        print(i, t)
