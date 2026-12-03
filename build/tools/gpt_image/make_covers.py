#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""OpenAI 이미지 API로 강의 슬라이드실 표지(cover_05, cover_14)를 만든다.
준비: pip install openai pillow  ·  export OPENAI_API_KEY=sk-...
사용: python3 build/tools/gpt_image/make_covers.py [--model gpt-image-2] [--only cover_05] [--n 2] [--no-refs]
  - 캐릭터 그림(build/sprites)을 참고 그림으로 함께 보내 인물 모양을 맞춘다(images.edit). --no-refs면 글만으로 만든다(images.generate).
  - 결과는 incoming/cover_NN_v1.png, _v2.png … 로 저장한다. 마음에 드는 것을 고른 뒤 apply_covers.py로 반영한다.
  - 모델 이름은 OpenAI 문서(Image generation 가이드)에서 현재 이름을 확인해 --model로 넘긴다."""
import argparse, base64, io, json, os, sys
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(HERE)))
REF = {'doc': 'doc_e08', 'asst': 'asst_e13', 'fly': 'fly_e08', 'robo': 'robo_e13', 'sia': 'sia_e13', 'moa': 'moa_e13', 'x1': 'x1_e13', 'x2': 'x2_e13', 'x3': 'x3_e13'}
NAME = {'doc': 'the doctor (lab coat, glasses, grey-black hair)', 'asst': 'Haru the assistant', 'fly': 'the fruit-fly researcher', 'robo': 'the abacus robot',
        'sia': 'intern Sia', 'moa': 'intern Moa', 'x1': 'X1', 'x2': 'X2', 'x3': 'X3'}


def ref_png(who):
    im = Image.open(os.path.join(ROOT, 'build', 'sprites', who, REF[who] + '.webp')).convert('RGBA')
    bg = Image.new('RGBA', im.size, 'white'); bg.alpha_composite(im)
    big = bg.convert('RGB').resize((im.width * 4, im.height * 4), Image.NEAREST)
    b = io.BytesIO(); big.save(b, 'PNG'); b.seek(0); b.name = who + '.png'
    return b


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--model', default='gpt-image-2')
    ap.add_argument('--only'); ap.add_argument('--n', type=int, default=2)
    ap.add_argument('--size', default='1536x1024'); ap.add_argument('--quality', default='high')
    ap.add_argument('--no-refs', action='store_true')
    a = ap.parse_args()
    from openai import OpenAI
    client = OpenAI()
    P = json.load(open(os.path.join(HERE, 'prompts.json'), encoding='utf-8'))
    out = os.path.join(ROOT, 'incoming'); os.makedirs(out, exist_ok=True)
    for it in P['items']:
        if a.only and it['id'] != a.only:
            continue
        who = ', '.join('%s = reference image %d' % (NAME[w], i + 1) for i, w in enumerate(it['refs']))
        prompt = P['common'] + ' Characters: ' + who + '. Scene: ' + it['scene']
        for k in range(a.n):
            if a.no_refs:
                r = client.images.generate(model=a.model, prompt=prompt, size=a.size, quality=a.quality)
            else:
                r = client.images.edit(model=a.model, image=[ref_png(w) for w in it['refs']], prompt=prompt, size=a.size, quality=a.quality)
            f = os.path.join(out, '%s_v%d.png' % (it['id'], k + 1))
            open(f, 'wb').write(base64.b64decode(r.data[0].b64_json))
            print('saved', f)


if __name__ == '__main__':
    main()
