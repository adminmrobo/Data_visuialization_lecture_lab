#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""외국어판 건물 안내도(index.xx.html)의 5·6·7·14층을 강의 슬라이드실 링크로 바꾼다.
zh는 중국어 슬라이드실, 나머지 언어는 한국어 슬라이드실(한국어·中文 자료를 함께 받음)로 잇는다. 사용: python3 build/tools/slide_floors.py"""
import os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
HREF = {5: ('w05-07', 1), 6: ('w05-07', 2), 7: ('w05-07', 3), 14: ('w11-14', 4)}
TXT = {
 'zh': ('课程幻灯片室 PART %d — 幻灯片 · 实操笔记本 · 数据（韩语 · 中文）', '幻灯片'),
 'en': ('Lecture slide room, PART %d — slides, practice notebook and data (Korean · Chinese)', 'Slides'),
 'ja': ('講義スライド室 PART %d — スライド・実習ノートブック・データ（韓国語・中国語）', 'スライド'),
 'ru': ('Зал слайдов, PART %d — слайды, учебный блокнот и данные (корейский · китайский)', 'Слайды'),
 'uz': ('Maʼruza slaydlari xonasi, PART %d — slaydlar, amaliy daftar va maʼlumotlar (koreyscha · xitoycha)', 'Slaydlar'),
 'vi': ('Phòng slide bài giảng, PART %d — slide, sổ thực hành và dữ liệu (tiếng Hàn · tiếng Trung)', 'Slide'),
}
CSS = '.bld .fl.slides>.room .win{background:#bfe6ea;box-shadow:inset 0 -6px 0 #0b7a86}.bld .fl.slides>.room .pill{background:#e6f4f3;color:#0b7a86;border-color:#0b7a86}'
ROW = re.compile(r'<div class="fl off slot"><div class="no">([^<]*)</div><div class="room">(<span class="win"[^>]*></span><span class="t"><b>[^<]*</b>)<small>[^<]*</small></span><span class="pill">[^<]*</span></div></div>')
for lang, (small, pill) in TXT.items():
    p = os.path.join(ROOT, 'index.%s.html' % lang)
    if not os.path.exists(p):
        continue
    s = open(p, encoding='utf-8').read()
    def rep(m):
        n = int(re.search(r'\d+', m.group(1)).group(0))
        if n not in HREF:
            return m.group(0)
        key, part = HREF[n]
        href = 'weeks/%s_slides%s.html#part%d' % (key, '.zh' if lang == 'zh' else '', part)
        return '<div class="fl slides"><div class="no">%s</div><a class="room" href="%s">%s<small>%s</small></span><span class="pill">%s</span></a></div>' % (m.group(1), href, m.group(2), small % part, pill)
    s2 = ROW.sub(rep, s)
    if CSS not in s2:
        s2 = s2.replace('</style>', CSS + '</style>', 1)
    if s2 != s:
        open(p, 'w', encoding='utf-8').write(s2)
    print(lang, s2.count('class="fl slides"'))
