#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""保留原模板背景，只更新正文文字"""
from pptx import Presentation

src = r'C:\Users\Administrator\.openclaw\workspace\assets\医院合作拉新模板.pptx'
out = r'C:\Users\Administrator\.openclaw\workspace\assets\医院合作拉新_final.pptx'

prs = Presentation(src)

def safe_set_text(shape, new_text):
    if not shape.has_text_frame:
        return False
    tf = shape.text_frame
    if not tf.paragraphs or not tf.paragraphs[0].runs:
        return False
    para = tf.paragraphs[0]
    para.runs[0].text = new_text
    for r in para.runs[1:]:
        r.text = ''
    return True

# Slide 1: Cover
s1 = prs.slides[0]
for shape in s1.shapes:
    if not shape.has_text_frame:
        continue
    t = shape.text_frame.paragraphs[0].text
    if '医院合作' in t or '拉新' in t:
        safe_set_text(shape, '医院合作拉新')
    if '汇报人' in t or '温进' in t:
        safe_set_text(shape, '汇报人：温进雁')

# Slide 2: 医院合作回顾
s2 = prs.slides[1]
for shape in s2.shapes:
    if not shape.has_text_frame:
        continue
    t = shape.text_frame.paragraphs[0].text
    if '宣传科' in t and ('对接' in t or '统战' in t):
        safe_set_text(shape, '1. 与医院宣传科/统战科建立对接')
    elif '评价大赛' in t:
        safe_set_text(shape, '2. 介绍医院评价大赛机制')
    elif '医务科' in t or '全院通知' in t:
        safe_set_text(shape, '3. 宣传科与医务科协同，发送大赛全院通知')
    elif '科室主任' in t or '科会' in t:
        safe_set_text(shape, '4. 宣传科触达各科室主任，沟通科会安排')
    elif '拉新' in t or '完成' in t:
        safe_set_text(shape, '5. 科会现场触达医生，完成拉新')

# Slide 3: 四个主要卡点
s3 = prs.slides[2]
for shape in s3.shapes:
    if not shape.has_text_frame:
        continue
    t = shape.text_frame.paragraphs[0].text
    if '四个' in t or '卡点' in t:
        safe_set_text(shape, '四个主要卡点')
        break
for shape in s3.shapes:
    if not shape.has_text_frame or not shape.name.startswith('内容占位'):
        continue
    items = [
        '1. 自上而下的推动方式，导致基层医生对平台认知不足',
        '2. 医院行政体系复杂，医务科对医生入驻支持力度有限',
        '3. 科主任将任务视为行政摊派，缺乏主动执行动力',
        '4. 主治/住院医职称证明获取困难，部分医生无法完成入驻',
    ]
    tf = shape.text_frame
    for i, para in enumerate(tf.paragraphs):
        if i < len(items) and para.runs:
            para.runs[0].text = items[i]
            for r in para.runs[1:]:
                r.text = ''
    break

# Slide 4: 诉求与建议
s4 = prs.slides[3]
for shape in s4.shapes:
    if not shape.has_text_frame:
        continue
    t = shape.text_frame.paragraphs[0].text
    if '希望' in t or '解决' in t:
        safe_set_text(shape, '诉求与建议')
        break
for shape in s4.shapes:
    if not shape.has_text_frame or not shape.name.startswith('内容占位'):
        continue
    items = [
        '1. 简化入驻流程',
        '   -> 医生扫脸认证即可完成入驻，资质材料可后续补全',
        '2. 科会经费支持',
        '   -> 提供科会餐饮，让医生有充分时间了解平台价值',
    ]
    tf = shape.text_frame
    for i, para in enumerate(tf.paragraphs):
        if i < len(items) and para.runs:
            para.runs[0].text = items[i]
            for r in para.runs[1:]:
                r.text = ''
    break

prs.save(out)
print(f'[OK] Saved: {out}')
