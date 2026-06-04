# -*- coding: utf-8 -*-
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.shapes import MSO_AUTO_SHAPE_TYPE as ST, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_VERTICAL_ANCHOR
from pptx.dml.color import RGBColor

BLACK = RGBColor(0, 0, 0)
WHITE = RGBColor(255, 255, 255)

prs = Presentation()
prs.slide_width = Inches(10)
prs.slide_height = Inches(17.8)
slide = prs.slides.add_slide(prs.slide_layouts[6])


def add_text_to_shape(shape, text, size=14, bold=False):
    tf = shape.text_frame
    tf.clear()
    tf.word_wrap = True
    tf.vertical_anchor = MSO_VERTICAL_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.name = 'SimSun'
    return shape


def add_box(kind, text, x, y, w, h, size=14, bold=False):
    shape = slide.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid()
    shape.fill.fore_color.rgb = WHITE
    shape.line.color.rgb = BLACK
    shape.line.width = Pt(1.25)
    add_text_to_shape(shape, text, size=size, bold=bold)
    return shape


def add_label(text, x, y, w=0.45, h=0.22, size=11):
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.clear()
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = True
    run.font.name = 'SimSun'
    return tb


def add_line(x1, y1, x2, y2):
    conn = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    conn.line.color.rgb = BLACK
    conn.line.width = Pt(1.1)
    return conn


def add_arrowhead(x, y, direction='down', size=0.12):
    tri = slide.shapes.add_shape(ST.ISOSCELES_TRIANGLE, Inches(x - size / 2), Inches(y - size / 2), Inches(size), Inches(size))
    tri.fill.solid()
    tri.fill.fore_color.rgb = BLACK
    tri.line.fill.background()
    tri.rotation = {'up': 0, 'right': 90, 'down': 180, 'left': 270}[direction]
    return tri


def bottom_center(box):
    return box['x'] + box['w'] / 2, box['y'] + box['h']


def top_center(box):
    return box['x'] + box['w'] / 2, box['y']


def left_mid(box):
    return box['x'], box['y'] + box['h'] / 2


def right_mid(box):
    return box['x'] + box['w'], box['y'] + box['h'] / 2


# Layout coordinates (inches)
boxes = {
    'start':      dict(x=4.1, y=0.45, w=1.8, h=0.45),
    'login':      dict(x=3.5, y=1.15, w=3.0, h=0.52),
    'module':     dict(x=3.5, y=1.95, w=3.0, h=0.52),
    'edit':       dict(x=3.5, y=2.75, w=3.0, h=0.52),
    'fill':       dict(x=3.4, y=3.55, w=3.2, h=0.70),
    'check':      dict(x=3.5, y=4.55, w=3.0, h=0.52),
    'd1':         dict(x=4.0, y=5.30, w=2.0, h=0.95),
    'return1':    dict(x=0.8, y=5.42, w=2.1, h=0.52),
    'save':       dict(x=3.5, y=6.62, w=3.0, h=0.52),
    'submit':     dict(x=3.5, y=7.42, w=3.0, h=0.52),
    'd2':         dict(x=4.0, y=8.20, w=2.0, h=0.95),
    'return2':    dict(x=0.8, y=8.32, w=2.1, h=0.52),
    'show':       dict(x=3.5, y=9.55, w=3.0, h=0.52),
    'search':     dict(x=3.5, y=10.35, w=3.0, h=0.52),
    'detail':     dict(x=3.5, y=11.15, w=3.0, h=0.52),
    'update':     dict(x=3.4, y=11.95, w=3.2, h=0.70),
    'd3':         dict(x=4.0, y=12.95, w=2.0, h=0.95),
    'free_read':  dict(x=3.5, y=14.25, w=3.0, h=0.52),
    'check_vip':  dict(x=7.0, y=13.05, w=2.2, h=0.52),
    'd4':         dict(x=7.1, y=13.85, w=2.0, h=0.95),
    'vip_read':   dict(x=6.95, y=15.10, w=2.3, h=0.52),
    'vip_tip':    dict(x=6.85, y=15.90, w=2.5, h=0.70),
    'interact':   dict(x=3.2, y=16.05, w=3.6, h=0.52),
    'end':        dict(x=4.1, y=16.85, w=1.8, h=0.45),
}

# Draw nodes
add_box(ST.FLOWCHART_TERMINATOR, '开始', **boxes['start'], size=14)
add_box(ST.ROUNDED_RECTANGLE, '作者登录系统', **boxes['login'])
add_box(ST.ROUNDED_RECTANGLE, '进入小说管理模块', **boxes['module'])
add_box(ST.ROUNDED_RECTANGLE, '新增/编辑小说信息', **boxes['edit'])
add_box(ST.ROUNDED_RECTANGLE, '填写小说基本信息\n与章节内容', **boxes['fill'])
add_box(ST.ROUNDED_RECTANGLE, '系统校验信息完整性', **boxes['check'])
add_box(ST.FLOWCHART_DECISION, '信息是否完整/合法？', **boxes['d1'], size=13)
add_box(ST.ROUNDED_RECTANGLE, '返回修改\n小说信息', **boxes['return1'], size=13)
add_box(ST.ROUNDED_RECTANGLE, '保存小说数据', **boxes['save'])
add_box(ST.ROUNDED_RECTANGLE, '提交管理员审核', **boxes['submit'])
add_box(ST.FLOWCHART_DECISION, '审核是否通过？', **boxes['d2'], size=13)
add_box(ST.ROUNDED_RECTANGLE, '退回作者修改', **boxes['return2'], size=13)
add_box(ST.ROUNDED_RECTANGLE, '前台展示小说', **boxes['show'])
add_box(ST.ROUNDED_RECTANGLE, '读者检索/浏览', **boxes['search'])
add_box(ST.ROUNDED_RECTANGLE, '查看小说详情', **boxes['detail'])
add_box(ST.ROUNDED_RECTANGLE, '更新点击量并\n加载章节列表', **boxes['update'])
add_box(ST.FLOWCHART_DECISION, '是否为VIP章节？', **boxes['d3'], size=13)
add_box(ST.ROUNDED_RECTANGLE, '直接阅读章节内容', **boxes['free_read'])
add_box(ST.ROUNDED_RECTANGLE, '校验VIP权限', **boxes['check_vip'])
add_box(ST.FLOWCHART_DECISION, '用户是否具备\nVIP权限？', **boxes['d4'], size=13)
add_box(ST.ROUNDED_RECTANGLE, '阅读VIP章节内容', **boxes['vip_read'])
add_box(ST.ROUNDED_RECTANGLE, '提示开通会员后阅读', **boxes['vip_tip'], size=13)
add_box(ST.ROUNDED_RECTANGLE, '收藏/评论/继续阅读', **boxes['interact'])
add_box(ST.FLOWCHART_TERMINATOR, '结束', **boxes['end'], size=14)

# Main vertical flow
main_pairs = [('start', 'login'), ('login', 'module'), ('module', 'edit'), ('edit', 'fill'), ('fill', 'check'), ('check', 'd1')]
for a, b in main_pairs:
    x1, y1 = bottom_center(boxes[a])
    x2, y2 = top_center(boxes[b])
    add_line(x1, y1, x2, y2)
    add_arrowhead(x2, y2, 'down')

# d1 yes -> save
x1, y1 = bottom_center(boxes['d1'])
x2, y2 = top_center(boxes['save'])
add_line(x1, y1, x2, y2)
add_arrowhead(x2, y2, 'down')
add_label('是', x2 + 0.12, (y1 + y2) / 2 - 0.08)

# save -> submit -> d2
for a, b in [('save', 'submit'), ('submit', 'd2')]:
    x1, y1 = bottom_center(boxes[a])
    x2, y2 = top_center(boxes[b])
    add_line(x1, y1, x2, y2)
    add_arrowhead(x2, y2, 'down')

# d2 yes -> show -> search -> detail -> update -> d3
x1, y1 = bottom_center(boxes['d2'])
x2, y2 = top_center(boxes['show'])
add_line(x1, y1, x2, y2)
add_arrowhead(x2, y2, 'down')
add_label('是', x2 + 0.12, (y1 + y2) / 2 - 0.08)
for a, b in [('show', 'search'), ('search', 'detail'), ('detail', 'update'), ('update', 'd3')]:
    x1, y1 = bottom_center(boxes[a])
    x2, y2 = top_center(boxes[b])
    add_line(x1, y1, x2, y2)
    add_arrowhead(x2, y2, 'down')

# d3 no -> free_read
x1, y1 = bottom_center(boxes['d3'])
x2, y2 = top_center(boxes['free_read'])
add_line(x1, y1, x2, y2)
add_arrowhead(x2, y2, 'down')
add_label('否', x2 + 0.12, (y1 + y2) / 2 - 0.08)

# free_read -> interact -> end
for a, b in [('free_read', 'interact'), ('interact', 'end')]:
    x1, y1 = bottom_center(boxes[a])
    x2, y2 = top_center(boxes[b])
    add_line(x1, y1, x2, y2)
    add_arrowhead(x2, y2, 'down')

# d1 no branch to return1
x1, y1 = left_mid(boxes['d1'])
x2, y2 = right_mid(boxes['return1'])
add_line(x1, y1, x2, y2)
add_arrowhead(x2, y2, 'left')
add_label('否', (x1 + x2) / 2 - 0.05, y1 - 0.22)
# return1 back to fill
cx = boxes['return1']['x'] + boxes['return1']['w'] / 2
line_y = boxes['fill']['y'] + boxes['h'] / 2 if False else boxes['fill']['y'] + boxes['fill']['h'] / 2
add_line(cx, boxes['return1']['y'], cx, line_y)
add_line(cx, line_y, boxes['fill']['x'], line_y)
add_arrowhead(boxes['fill']['x'], line_y, 'right')

# d2 no branch to return2
x1, y1 = left_mid(boxes['d2'])
x2, y2 = right_mid(boxes['return2'])
add_line(x1, y1, x2, y2)
add_arrowhead(x2, y2, 'left')
add_label('否', (x1 + x2) / 2 - 0.05, y1 - 0.22)
# return2 back to edit
cx = boxes['return2']['x'] + boxes['return2']['w'] / 2
back_y = boxes['edit']['y'] + boxes['edit']['h'] / 2
add_line(cx, boxes['return2']['y'], cx, back_y)
add_line(cx, back_y, boxes['edit']['x'], back_y)
add_arrowhead(boxes['edit']['x'], back_y, 'right')

# d3 yes -> check_vip
x1, y1 = right_mid(boxes['d3'])
x2, y2 = left_mid(boxes['check_vip'])
add_line(x1, y1, x2, y2)
add_arrowhead(x2, y2, 'right')
add_label('是', (x1 + x2) / 2 - 0.02, y1 - 0.22)

# check_vip -> d4
x1, y1 = bottom_center(boxes['check_vip'])
x2, y2 = top_center(boxes['d4'])
add_line(x1, y1, x2, y2)
add_arrowhead(x2, y2, 'down')

# d4 yes -> vip_read
x1, y1 = bottom_center(boxes['d4'])
x2, y2 = top_center(boxes['vip_read'])
add_line(x1, y1, x2, y2)
add_arrowhead(x2, y2, 'down')
add_label('是', x2 + 0.10, (y1 + y2) / 2 - 0.08)

# vip_read to interact (left then down)
start_x, start_y = bottom_center(boxes['vip_read'])
mid_y = start_y + 0.35
inter_x, inter_top = top_center(boxes['interact'])
add_line(start_x, start_y, start_x, mid_y)
add_line(start_x, mid_y, inter_x, mid_y)
add_line(inter_x, mid_y, inter_x, inter_top)
add_arrowhead(inter_x, inter_top, 'down')

# d4 no -> vip_tip
x1, y1 = right_mid(boxes['d4'])
# route right a bit, down, then left into tip top-center
route_x = 9.45
route_y = boxes['vip_tip']['y'] + boxes['vip_tip']['h'] / 2
add_line(x1, y1, route_x, y1)
add_line(route_x, y1, route_x, route_y)
add_line(route_x, route_y, boxes['vip_tip']['x'] + boxes['vip_tip']['w'], route_y)
add_arrowhead(boxes['vip_tip']['x'] + boxes['vip_tip']['w'], route_y, 'left')
add_label('否', x1 + 0.10, y1 - 0.22)

# vip_tip -> end (left then down)
start_x = boxes['vip_tip']['x'] + boxes['vip_tip']['w'] / 2
start_y = boxes['vip_tip']['y'] + boxes['vip_tip']['h']
end_x, end_y = top_center(boxes['end'])
route_y = start_y + 0.22
add_line(start_x, start_y, start_x, route_y)
add_line(start_x, route_y, end_x, route_y)
add_line(end_x, route_y, end_x, end_y)
add_arrowhead(end_x, end_y, 'down')

# Caption
caption = slide.shapes.add_textbox(Inches(2.6), Inches(17.35), Inches(4.8), Inches(0.28))
tf = caption.text_frame
p = tf.paragraphs[0]
p.alignment = PP_ALIGN.CENTER
run = p.add_run()
run.text = '图4-10 小说管理流程图'
run.font.size = Pt(14)
run.font.bold = True
run.font.name = 'SimSun'

out = r'D:\桌面\帮写论文\图4-10_小说管理流程图.pptx'
prs.save(out)
print(out)
