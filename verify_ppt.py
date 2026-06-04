# -*- coding: utf-8 -*-
from pptx import Presentation
prs = Presentation(r"D:\桌面\帮写论文\图4-10_小说管理流程图.pptx")
print('slides', len(prs.slides))
for i, slide in enumerate(prs.slides, 1):
    texts = []
    for shape in slide.shapes:
        if hasattr(shape, 'text') and shape.text.strip():
            texts.append(shape.text.strip())
    print('slide', i, 'texts:', ' | '.join(texts[:12]))
