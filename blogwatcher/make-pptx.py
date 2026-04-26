#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""生成"医院合作拉新"美化版PPT"""

from pptx import Presentation
from pptx.util import Pt, Cm, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt
import sys

# 颜色定义
COLOR_BG = RGBColor(0x0A, 0x2D, 0x5E)       # 深蓝背景
COLOR_ACCENT = RGBColor(0x55, 0xBF, 0xBE)  # 青绿强调
COLOR_ACCENT2 = RGBColor(0x88, 0xD2, 0xD1) # 浅青
COLOR_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
COLOR_DARK = RGBColor(0x1A, 0x1A, 0x2E)
COLOR_GRAY = RGBColor(0x66, 0x66, 0x66)
COLOR_LIGHT_BG = RGBColor(0xEE, 0xF8, 0xF8)

prs = Presentation()
prs.slide_width = Cm(33.867)
prs.slide_height = Cm(19.05)

BLANK_LAYOUT = prs.slide_layouts[6]  # blank

def add_background(slide, color):
    """添加纯色背景"""
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_triangles(slide):
    """右上角装饰三角形"""
    from pptx.util import Emu
    from pptx.enum.shapes import MSO_SHAPE_TYPE
    # 使用三个直角三角形堆叠
    pass

def add_textbox(slide, left, top, width, height, text, font_size=18,
                bold=False, color=None, align=PP_ALIGN.LEFT,
                font_name='Microsoft YaHei'):
    """通用文本框"""
    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(font_size)
    run.font.bold = bold
    run.font.name = font_name
    run.font.color.rgb = color if color else COLOR_WHITE
    return txBox

def add_bullet_text(slide, left, top, width, height, items, font_size=16,
                     color=None, line_spacing=1.5):
    """带编号的列表文本框"""
    from pptx.util import Pt
    from pptx.oxml.ns import qn
    from lxml import etree

    txBox = slide.shapes.add_textbox(left, top, width, height)
    tf = txBox.text_frame
    tf.word_wrap = True

    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.space_before = Pt(6)
        p.space_after = Pt(4)

        # 编号
        run_num = p.add_run()
        run_num.text = f"{i+1}. "
        run_num.font.size = Pt(font_size)
        run_num.font.bold = True
        run_num.font.name = 'Microsoft YaHei'
        run_num.font.color.rgb = COLOR_ACCENT

        # 内容
        run_text = p.add_run()
        run_text.text = item
        run_text.font.size = Pt(font_size)
        run_text.font.bold = False
        run_text.font.name = 'Microsoft YaHei'
        run_text.font.color.rgb = color if color else COLOR_DARK

    return txBox

# ─────────────────────────────────────────────
# Slide 1: 封面
# ─────────────────────────────────────────────
s1 = prs.slides.add_slide(BLANK_LAYOUT)
add_background(s1, COLOR_BG)

# 装饰三角形（用形状模拟）
from pptx.util import Emu
from pptx.enum.shapes import MSO_SHAPE

# 大三角形背景
tri1 = s1.shapes.add_shape(MSO_SHAPE.RIGHT_TRIANGLE, Cm(17), Cm(0), Cm(17), Cm(19.05))
tri1.rotation = 180
tri1.fill.solid()
tri1.fill.fore_color.rgb = RGBColor(0x55, 0xBF, 0xBE)
tri1.line.fill.background()

tri2 = s1.shapes.add_shape(MSO_SHAPE.RIGHT_TRIANGLE, Cm(22), Cm(0), Cm(12), Cm(13.5))
tri2.rotation = 180
tri2.fill.solid()
tri2.fill.fore_color.rgb = RGBColor(0x88, 0xD2, 0xD1)
tri2.line.fill.background()

# 标题
add_textbox(s1, Cm(1.5), Cm(6.5), Cm(16), Cm(3),
            "医院合作拉新",
            font_size=48, bold=True, color=COLOR_WHITE, align=PP_ALIGN.LEFT)

# 分隔线
line_box = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Cm(1.5), Cm(10.2), Cm(8), Cm(0.08))
line_box.fill.solid()
line_box.fill.fore_color.rgb = COLOR_ACCENT
line_box.line.fill.background()

# 副标题
add_textbox(s1, Cm(1.5), Cm(10.8), Cm(12), Cm(1.5),
            "汇报人：温进雁  |  百度健康",
            font_size=20, bold=False, color=COLOR_ACCENT2, align=PP_ALIGN.LEFT)

# ─────────────────────────────────────────────
# Slide 2: 医院合作回顾
# ─────────────────────────────────────────────
s2 = prs.slides.add_slide(BLANK_LAYOUT)
add_background(s2, COLOR_WHITE)

# 顶部深蓝条
top_bar = s2.shapes.add_shape(MSO_SHAPE.RECTANGLE, Cm(0), Cm(0), Cm(33.867), Cm(2.5))
top_bar.fill.solid()
top_bar.fill.fore_color.rgb = COLOR_BG
top_bar.line.fill.background()

# 标题
add_textbox(s2, Cm(0.8), Cm(0.5), Cm(20), Cm(1.5),
            "医院合作回顾",
            font_size=28, bold=True, color=COLOR_WHITE, align=PP_ALIGN.LEFT)

# 副标题说明
add_textbox(s2, Cm(0.8), Cm(2.8), Cm(30), Cm(1),
            "—— 自上而下的五步推进流程",
            font_size=14, bold=False, color=COLOR_GRAY, align=PP_ALIGN.LEFT)

# 编号卡片
items = [
    ("01", "对接科室", "与医院宣传科/统战科建立对接关系"),
    ("02", "介绍大赛", "介绍医院评价大赛机制，明确合作价值"),
    ("03", "全院通知", "宣传科与医务科协同，发送大赛全院通知"),
    ("04", "科会沟通", "宣传科触达各科室主任，沟通科会安排"),
    ("05", "完成拉新", "科会现场触达医生，完成注册拉新"),
]

card_left = Cm(0.8)
card_top = Cm(4.2)
card_w = Cm(6.0)
card_h = Cm(3.2)
card_gap = Cm(0.4)

for i, (num, title, desc) in enumerate(items):
    x = card_left + i * (card_w + card_gap)

    # 卡片背景
    card = s2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, card_top, card_w, card_h)
    card.fill.solid()
    card.fill.fore_color.rgb = COLOR_LIGHT_BG
    card.line.fill.background()

    # 编号圆圈
    circle = s2.shapes.add_shape(MSO_SHAPE.OVAL, x + Cm(0.3), card_top + Cm(0.3), Cm(0.9), Cm(0.9))
    circle.fill.solid()
    circle.fill.fore_color.rgb = COLOR_ACCENT
    circle.line.fill.background()

    # 编号文字
    add_textbox(s2, x + Cm(0.3), card_top + Cm(0.4), Cm(0.9), Cm(0.8),
                num, font_size=18, bold=True, color=COLOR_WHITE, align=PP_ALIGN.CENTER)

    # 标题
    add_textbox(s2, x + Cm(0.2), card_top + Cm(1.3), card_w - Cm(0.4), Cm(0.6),
                title, font_size=14, bold=True, color=COLOR_BG, align=PP_ALIGN.LEFT)

    # 描述
    add_textbox(s2, x + Cm(0.2), card_top + Cm(1.9), card_w - Cm(0.4), Cm(1.2),
                desc, font_size=10, bold=False, color=COLOR_GRAY, align=PP_ALIGN.LEFT)

# ─────────────────────────────────────────────
# Slide 3: 遇到问题
# ─────────────────────────────────────────────
s3 = prs.slides.add_slide(BLANK_LAYOUT)
add_background(s3, COLOR_BG)

# 左侧装饰
tri_l = s3.shapes.add_shape(MSO_SHAPE.RIGHT_TRIANGLE, Cm(0), Cm(0), Cm(4), Cm(19.05))
tri_l.rotation = 0
tri_l.fill.solid()
tri_l.fill.fore_color.rgb = RGBColor(0x06, 0x1F, 0x45)
tri_l.line.fill.background()

# 标题
add_textbox(s3, Cm(1.2), Cm(0.8), Cm(20), Cm(1.5),
            "遇到的问题",
            font_size=32, bold=True, color=COLOR_WHITE, align=PP_ALIGN.LEFT)

add_textbox(s3, Cm(1.2), Cm(2.3), Cm(25), Cm(0.8),
            "当前推进过程中的四个核心卡点",
            font_size=14, bold=False, color=COLOR_ACCENT2, align=PP_ALIGN.LEFT)

problems = [
    ("认知断层", "医院合作自上而下推动\n基层医生对平台认知不足"),
    ("行政阻力", "医务科对医生入驻支持力度有限\n科室配合度不高"),
    ("动力不足", "科主任将任务视为行政摊派\n缺乏主动执行动力"),
    ("认证困难", "主治/住院医职称证明获取困难\n部分医生无法完成入驻"),
]

box_w = Cm(7.2)
box_h = Cm(3.0)
start_x = Cm(1.2)
start_y = Cm(3.8)
gap_x = Cm(0.5)
gap_y = Cm(0.5)

for i, (title, desc) in enumerate(problems):
    row = i // 3
    col = i % 3
    x = start_x + col * (box_w + gap_x)
    y = start_y + row * (box_h + gap_y)

    # 卡片
    card = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, box_w, box_h)
    card.fill.solid()
    card.fill.fore_color.rgb = RGBColor(0x11, 0x35, 0x6A)
    card.line.color.rgb = COLOR_ACCENT
    card.line.width = Pt(1)

    # 序号
    add_textbox(s3, x + Cm(0.3), y + Cm(0.3), Cm(1), Cm(0.8),
                f"0{i+1}", font_size=24, bold=True, color=COLOR_ACCENT, align=PP_ALIGN.LEFT)

    # 标题
    add_textbox(s3, x + Cm(0.3), y + Cm(1.1), box_w - Cm(0.6), Cm(0.6),
                title, font_size=16, bold=True, color=COLOR_WHITE, align=PP_ALIGN.LEFT)

    # 描述
    add_textbox(s3, x + Cm(0.3), y + Cm(1.7), box_w - Cm(0.6), Cm(1.2),
                desc, font_size=11, bold=False, color=COLOR_ACCENT2, align=PP_ALIGN.LEFT)

# ─────────────────────────────────────────────
# Slide 4: 希望怎么解决
# ─────────────────────────────────────────────
s4 = prs.slides.add_slide(BLANK_LAYOUT)
add_background(s4, COLOR_WHITE)

# 顶部色块
top_bar4 = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Cm(0), Cm(0), Cm(33.867), Cm(2.5))
top_bar4.fill.solid()
top_bar4.fill.fore_color.rgb = COLOR_BG
top_bar4.line.fill.background()

add_textbox(s4, Cm(0.8), Cm(0.5), Cm(20), Cm(1.5),
            "诉求与建议",
            font_size=28, bold=True, color=COLOR_WHITE, align=PP_ALIGN.LEFT)

# 两个大卡片
solutions = [
    ("诉求一", "简化入驻流程", COLOR_ACCENT,
     "医生扫脸认证即可完成入驻，\n资质材料可后续补全，降低\n入驻门槛，提升完成率。"),
    ("诉求二", "科会经费支持", RGBColor(0xE8, 0x6A, 0x3A),
     "提供科会餐饮支持，让医生\n边用餐边了解平台，有充分\n时间思考和提问。"),
]

card_y = Cm(3.5)
card_h4 = Cm(7.5)
for i, (tag, title, color, desc) in enumerate(solutions):
    x = Cm(0.8) + i * Cm(8.5)
    w = Cm(7.8)

    # 背景
    c = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, card_y, w, card_h4)
    c.fill.solid()
    c.fill.fore_color.rgb = COLOR_LIGHT_BG
    c.line.fill.background()

    # 顶部色条
    strip = s4.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, card_y, w, Cm(1.2))
    strip.fill.solid()
    strip.fill.fore_color.rgb = color
    strip.line.fill.background()

    # 标签
    add_textbox(s4, x + Cm(0.4), card_y + Cm(0.2), w - Cm(0.8), Cm(0.8),
                tag, font_size=14, bold=True, color=COLOR_WHITE, align=PP_ALIGN.LEFT)

    # 标题
    add_textbox(s4, x + Cm(0.4), card_y + Cm(1.5), w - Cm(0.8), Cm(1.2),
                title, font_size=22, bold=True, color=color, align=PP_ALIGN.LEFT)

    # 箭头（用三角形）
    arrow = s4.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, x + Cm(0.4), card_y + Cm(3.0), Cm(1.5), Cm(0.5))
    arrow.fill.solid()
    arrow.fill.fore_color.rgb = color
    arrow.line.fill.background()

    # 描述
    add_textbox(s4, x + Cm(0.4), card_y + Cm(3.7), w - Cm(0.8), Cm(3.5),
                desc, font_size=13, bold=False, color=COLOR_DARK, align=PP_ALIGN.LEFT)

# ─────────────────────────────────────────────
# Slide 5: 下一步
# ─────────────────────────────────────────────
s5 = prs.slides.add_slide(BLANK_LAYOUT)
add_background(s5, COLOR_BG)

# 装饰
tri_s5 = s5.shapes.add_shape(MSO_SHAPE.RIGHT_TRIANGLE, Cm(22), Cm(0), Cm(12), Cm(19.05))
tri_s5.rotation = 180
tri_s5.fill.solid()
tri_s5.fill.fore_color.rgb = RGBColor(0x06, 0x1F, 0x45)
tri_s5.line.fill.background()

add_textbox(s5, Cm(1.2), Cm(0.8), Cm(20), Cm(1.5),
            "下一步计划",
            font_size=32, bold=True, color=COLOR_WHITE, align=PP_ALIGN.LEFT)

add_textbox(s5, Cm(1.2), Cm(2.3), Cm(25), Cm(0.8),
            "Q2 重点推进方向",
            font_size=14, bold=False, color=COLOR_ACCENT2, align=PP_ALIGN.LEFT)

next_steps = [
    ("重点医院", "选择2-3家意愿度高的医院\n作为Q2重点突破对象"),
    ("试点科室", "每个医院先找一个科室\n做深度试点，产出标杆案例"),
    ("资源申请", "向总部申请科会经费支持\n简化认证流程的技术需求"),
    ("定期复盘", "每月一次复盘会\n追踪入驻数据和医生反馈"),
]

ns_left = Cm(1.2)
ns_top = Cm(3.8)
ns_w = Cm(7.0)
ns_h = Cm(3.5)

for i, (title, desc) in enumerate(next_steps):
    row = i // 2
    col = i % 2
    x = ns_left + col * (ns_w + Cm(1.2))
    y = ns_top + row * (ns_h + Cm(0.8))

    # 卡片
    c = s5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, ns_w, ns_h)
    c.fill.solid()
    c.fill.fore_color.rgb = RGBColor(0x11, 0x35, 0x6A)
    c.line.color.rgb = COLOR_ACCENT
    c.line.width = Pt(1)

    # 编号
    add_textbox(s5, x + Cm(0.4), y + Cm(0.3), Cm(1.2), Cm(1),
                f"0{i+1}", font_size=28, bold=True, color=COLOR_ACCENT, align=PP_ALIGN.LEFT)

    # 标题
    add_textbox(s5, x + Cm(0.4), y + Cm(1.3), ns_w - Cm(0.8), Cm(0.8),
                title, font_size=18, bold=True, color=COLOR_WHITE, align=PP_ALIGN.LEFT)

    # 描述
    add_textbox(s5, x + Cm(0.4), y + Cm(2.1), ns_w - Cm(0.8), Cm(1.3),
                desc, font_size=12, bold=False, color=COLOR_ACCENT2, align=PP_ALIGN.LEFT)

# ─────────────────────────────────────────────
# 保存
# ─────────────────────────────────────────────
OUTPUT = 'C:\\tmp\\医院合作拉新_美化版.pptx'
prs.save(OUTPUT)
print(f'[OK] Generated: {OUTPUT}')
