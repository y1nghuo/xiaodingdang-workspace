#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
sys.stdout.reconfigure(encoding='utf-8')
from pptx import Presentation

orig = Presentation(r'C:\Users\Administrator\.openclaw\workspace\assets\医院合作拉新模板.pptx')
final = Presentation(r'C:\Users\Administrator\.openclaw\workspace\assets\医院合作拉新_final.pptx')

for i in range(5):
    o_shapes = list(orig.slides[i].shapes)
    f_shapes = list(final.slides[i].shapes)
    print('=== Slide {} ==='.format(i+1))
    for os in o_shapes:
        if not os.has_text_frame:
            continue
        ot = os.text_frame.paragraphs[0].text.strip()
        if not ot:
            continue
        found = False
        for fs in f_shapes:
            if not fs.has_text_frame:
                continue
            ft = fs.text_frame.paragraphs[0].text.strip()
            if ot == ft:
                found = True
        tag = 'SAME' if found else 'DIFF'
        print('  {}: {}'.format(tag, ot[:80]))
