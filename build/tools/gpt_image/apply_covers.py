#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""GPT 이미지 꾸러미(dv_slide_room_gpt)에서 돌려받은 out/ 그림을 사이트에 넣는다.
  cover_NN → assets/img/cover_NN.webp(1920×1080) + og_NN.png(1440×756) + src/ 원본
  part_NN  → assets/img/part_NN.webp(1920×1080) — 강의 슬라이드실 파트 머리 그림
사용: python3 build/tools/gpt_image/apply_covers.py 받은폴더/out/*.webp
      python3 build/build.py && python3 build/tools/i18n_keep.py && python3 build/tools/kg_keep.py && python3 build/tools/slide_floors.py && python3 build/tools/px_keep.py"""
import os, re, sys
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
IMG = os.path.join(ROOT, 'assets', 'img')


def crop(im, ratio):
    w, h = im.size
    if w / h > ratio:
        nw = int(h * ratio); x = (w - nw) // 2; return im.crop((x, 0, x + nw, h))
    nh = int(w / ratio); y = (h - nh) // 2; return im.crop((0, y, w, y + nh))


def whiten(im, t=244):
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b = px[x, y]
            if r >= t and g >= t and b >= t:
                px[x, y] = (255, 255, 255)
    return im


for f in sys.argv[1:]:
    m = re.search(r'(cover|part)_(\d\d)', os.path.basename(f))
    if not m:
        print('skip', f); continue
    kind, num = m.groups(); key = '%s_%s' % (kind, num)
    im = whiten(Image.open(f).convert('RGB'))
    os.makedirs(os.path.join(IMG, 'src'), exist_ok=True)
    im.save(os.path.join(IMG, 'src', '%s_%dx%d.webp' % (key, im.width, im.height)), lossless=True)
    crop(im, 16 / 9).resize((1920, 1080), Image.LANCZOS).save(os.path.join(IMG, key + '.webp'), quality=92)
    if kind == 'cover':
        crop(im, 1440 / 756).resize((1440, 756), Image.LANCZOS).save(os.path.join(IMG, 'og_%s.png' % num), optimize=True)
    print('applied', key)
