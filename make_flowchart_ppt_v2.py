# -*- coding: utf-8 -*-
from PIL import Image, ImageDraw, ImageFont
from pptx import Presentation
from pptx.util import Inches
from pathlib import Path

OUT_DIR = Path(r"D:\桌面\帮写论文")
PNG_PATH = OUT_DIR / "图4-10_小说管理流程图_优化版.png"
PPT_PATH = OUT_DIR / "图4-10_小说管理流程图_优化版.pptx"

W, H = 2000, 3200
MARGIN = 90
img = Image.new('RGB', (W, H), 'white')
d = ImageDraw.Draw(img)

font_path = r"C:\Windows\Fonts\simsun.ttc"
font = ImageFont.truetype(font_path, 34)
font_small = ImageFont.truetype(font_path, 26)
font_tiny = ImageFont.truetype(font_path, 22)
font_caption = ImageFont.truetype(font_path, 36)

LINE_W = 4
BLACK = (0, 0, 0)


def center_text(x1, y1, x2, y2, text, fnt, fill=BLACK, spacing=4):
    bbox = d.multiline_textbbox((0, 0), text, font=fnt, spacing=spacing, align='center')
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    x = (x1 + x2 - tw) / 2
    y = (y1 + y2 - th) / 2 - 2
    d.multiline_text((x, y), text, font=fnt, fill=fill, spacing=spacing, align='center')


def draw_terminator(cx, y, w=300, h=60, text=''):
    x1, y1, x2, y2 = cx - w // 2, y, cx + w // 2, y + h
    d.rounded_rectangle((x1, y1, x2, y2), radius=h // 2, outline=BLACK, width=LINE_W, fill='white')
    center_text(x1, y1, x2, y2, text, font)
    return {'x1': x1, 'y1': y1, 'x2': x2, 'y2': y2, 'cx': cx, 'cy': (y1+y2)//2}


def draw_process(cx, y, w=560, h=74, text=''):
    x1, y1, x2, y2 = cx - w // 2, y, cx + w // 2, y + h
    d.rounded_rectangle((x1, y1, x2, y2), radius=10, outline=BLACK, width=LINE_W, fill='white')
    f = font_small if '\n' in text or len(text) > 12 else font
    center_text(x1, y1, x2, y2, text, f)
    return {'x1': x1, 'y1': y1, 'x2': x2, 'y2': y2, 'cx': cx, 'cy': (y1+y2)//2}


def draw_decision(cx, y, w=340, h=150, text=''):
    pts = [(cx, y), (cx + w // 2, y + h // 2), (cx, y + h), (cx - w // 2, y + h // 2)]
    d.polygon(pts, outline=BLACK, width=LINE_W, fill='white')
    center_text(cx - w // 2 + 20, y + 10, cx + w // 2 - 20, y + h - 10, text, font_small)
    return {'x1': cx - w // 2, 'y1': y, 'x2': cx + w // 2, 'y2': y + h, 'cx': cx, 'cy': y + h // 2}


def draw_arrow_head(x, y, direction='down', size=18):
    if direction == 'down':
        pts = [(x, y), (x - size, y - size), (x + size, y - size)]
    elif direction == 'up':
        pts = [(x, y), (x - size, y + size), (x + size, y + size)]
    elif direction == 'left':
        pts = [(x, y), (x + size, y - size), (x + size, y + size)]
    else:  # right
        pts = [(x, y), (x - size, y - size), (x - size, y + size)]
    d.polygon(pts, fill=BLACK)


def v_arrow(x, y1, y2):
    d.line((x, y1, x, y2), fill=BLACK, width=LINE_W)
    if y2 > y1:
        draw_arrow_head(x, y2, 'down')
    else:
        draw_arrow_head(x, y2, 'up')


def h_arrow(x1, y, x2):
    d.line((x1, y, x2, y), fill=BLACK, width=LINE_W)
    if x2 > x1:
        draw_arrow_head(x2, y, 'right')
    else:
        draw_arrow_head(x2, y, 'left')


def poly_arrow(points):
    for (x1, y1), (x2, y2) in zip(points, points[1:]):
        d.line((x1, y1, x2, y2), fill=BLACK, width=LINE_W)
    x1, y1 = points[-2]
    x2, y2 = points[-1]
    if abs(x2 - x1) > abs(y2 - y1):
        draw_arrow_head(x2, y2, 'right' if x2 > x1 else 'left')
    else:
        draw_arrow_head(x2, y2, 'down' if y2 > y1 else 'up')


def line_label(text, x, y):
    bbox = d.textbbox((0,0), text, font=font_tiny)
    pad = 4
    d.rectangle((x-pad, y-pad, x + (bbox[2]-bbox[0]) + pad, y + (bbox[3]-bbox[1]) + pad), fill='white')
    d.text((x, y), text, font=font_tiny, fill=BLACK)


CENTER_X = 1000
LEFT_X = 380
RIGHT_X = 1570

start = draw_terminator(CENTER_X, 70, text='开始')
login = draw_process(CENTER_X, 170, text='作者登录系统')
module = draw_process(CENTER_X, 280, text='进入小说管理模块')
edit = draw_process(CENTER_X, 390, text='新增/编辑小说信息')
basic = draw_process(CENTER_X, 500, h=92, text='填写小说名称、标签分类、\n作者姓名、封面、简介')
chapter = draw_process(CENTER_X, 630, text='维护章节内容')
check = draw_process(CENTER_X, 740, text='系统校验信息完整性')
d1 = draw_decision(CENTER_X, 860, text='信息是否\n完整/合法？')
return1 = draw_process(LEFT_X, 900, text='返回修改小说信息', w=360)
save = draw_process(CENTER_X, 1060, text='保存小说数据')
submit = draw_process(CENTER_X, 1170, text='提交管理员审核')
d2 = draw_decision(CENTER_X, 1290, text='审核是否\n通过？')
return2 = draw_process(LEFT_X, 1330, text='退回作者修改', w=320)
modify = draw_process(LEFT_X, 1450, h=92, text='修改小说信息\n或章节内容', w=320)
show = draw_process(CENTER_X, 1490, text='前台展示小说')
search = draw_process(CENTER_X, 1600, h=92, text='读者按书名、标签、\n作者、分类检索')
detail = draw_process(CENTER_X, 1730, text='查看小说详情')
click = draw_process(CENTER_X, 1840, text='系统更新点击量')
load = draw_process(CENTER_X, 1950, text='加载章节列表')
d3 = draw_decision(CENTER_X, 2070, text='是否为VIP章节？')
free_read = draw_process(CENTER_X, 2260, text='直接阅读章节内容')
interact = draw_process(CENTER_X, 2420, h=92, text='收藏、评论或继续阅读')
end = draw_terminator(CENTER_X, 2590, text='结束')

vip_check = draw_process(RIGHT_X, 2065, h=92, text='判断用户是否\n具备VIP权限', w=420)
d4 = draw_decision(RIGHT_X, 2210, w=300, h=130, text='是否具备\nVIP权限？')
vip_read = draw_process(RIGHT_X, 2390, text='阅读VIP章节内容', w=420)
vip_tip = draw_process(RIGHT_X, 2550, h=92, text='提示开通会员后阅读', w=420)

# Main vertical arrows
for a, b in [(start, login), (login, module), (module, edit), (edit, basic), (basic, chapter), (chapter, check), (check, d1)]:
    v_arrow(a['cx'], a['y2'], b['y1'])

# d1 yes -> save
v_arrow(d1['cx'], d1['y2'], save['y1'])
line_label('是', d1['cx'] + 24, (d1['y2'] + save['y1'])//2 - 18)

# d1 no -> return1 -> back to basic
poly_arrow([(d1['x1'], d1['cy']), (return1['x2'], d1['cy']), (return1['x2'], return1['cy'])])
line_label('否', (d1['x1'] + return1['x2'])//2 - 10, d1['cy'] - 40)
poly_arrow([
    (return1['cx'], return1['y1']),
    (return1['cx'], basic['cy']),
    (basic['x1'], basic['cy'])
])

# save -> submit -> d2
v_arrow(save['cx'], save['y2'], submit['y1'])
v_arrow(submit['cx'], submit['y2'], d2['y1'])

# d2 no -> return2 -> modify -> back to submit
poly_arrow([(d2['x1'], d2['cy']), (return2['x2'], d2['cy']), (return2['x2'], return2['cy'])])
line_label('否', (d2['x1'] + return2['x2'])//2 - 10, d2['cy'] - 40)
v_arrow(return2['cx'], return2['y2'], modify['y1'])
poly_arrow([
    (modify['cx'], modify['y1']),
    (modify['cx'], submit['cy']),
    (submit['x1'], submit['cy'])
])

# d2 yes -> show -> search -> detail -> click -> load -> d3
v_arrow(d2['cx'], d2['y2'], show['y1'])
line_label('是', d2['cx'] + 24, (d2['y2'] + show['y1'])//2 - 18)
for a, b in [(show, search), (search, detail), (detail, click), (click, load), (load, d3)]:
    v_arrow(a['cx'], a['y2'], b['y1'])

# d3 no -> free_read -> interact -> end
v_arrow(d3['cx'], d3['y2'], free_read['y1'])
line_label('否', d3['cx'] + 24, (d3['y2'] + free_read['y1'])//2 - 18)
v_arrow(free_read['cx'], free_read['y2'], interact['y1'])
v_arrow(interact['cx'], interact['y2'], end['y1'])

# d3 yes -> vip_check -> d4
poly_arrow([(d3['x2'], d3['cy']), (vip_check['x1'], d3['cy']), (vip_check['x1'], vip_check['cy'])])
line_label('是', (d3['x2'] + vip_check['x1'])//2 - 8, d3['cy'] - 40)
v_arrow(vip_check['cx'], vip_check['y2'], d4['y1'])

# d4 yes -> vip_read -> interact
v_arrow(d4['cx'], d4['y2'], vip_read['y1'])
line_label('是', d4['cx'] + 22, (d4['y2'] + vip_read['y1'])//2 - 18)
poly_arrow([
    (vip_read['cx'], vip_read['y2']),
    (vip_read['cx'], interact['cy']),
    (interact['x2'], interact['cy'])
])

# d4 no -> vip_tip -> end
poly_arrow([(d4['x2'], d4['cy']), (vip_tip['cx'], d4['cy']), (vip_tip['cx'], vip_tip['y1'])])
line_label('否', (d4['x2'] + vip_tip['cx'])//2 - 8, d4['cy'] - 40)
poly_arrow([
    (vip_tip['cx'], vip_tip['y2']),
    (vip_tip['cx'], end['cy']),
    (end['x2'], end['cy'])
])

# Caption
caption = '图4-10 小说管理流程图'
cap_box = d.textbbox((0,0), caption, font=font_caption)
cap_w = cap_box[2] - cap_box[0]
d.text(((W - cap_w) / 2, 2735), caption, font=font_caption, fill=BLACK)

img.save(PNG_PATH)

# Embed into PPT as a single image to avoid WPS text rendering issues
prs = Presentation()
prs.slide_width = Inches(8.27)
prs.slide_height = Inches(11.69)
slide = prs.slides.add_slide(prs.slide_layouts[6])
slide.shapes.add_picture(str(PNG_PATH), 0, 0, width=prs.slide_width, height=prs.slide_height)
prs.save(PPT_PATH)

print(PNG_PATH)
print(PPT_PATH)
