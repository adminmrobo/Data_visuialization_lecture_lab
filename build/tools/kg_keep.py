#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""빌드 뒤 index.html·practice/index.html에 지식 색인(lab-kg) 블록을 git HEAD에서 다시 넣는다.
(색인은 ai-lab-retrofit으로 빌드 뒤에 덧붙인 것이라 빌드가 지운다.) 사용: python3 build/tools/kg_keep.py"""
import os, re, subprocess
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for rel in ('index.html', 'practice/index.html'):
    p = os.path.join(ROOT, rel); new = open(p, encoding='utf-8').read()
    if 'lab-kg' in new:
        continue
    try:
        old = subprocess.run(['git', '-C', ROOT, 'show', 'HEAD:' + rel], capture_output=True, text=True, check=True).stdout
    except subprocess.CalledProcessError:
        continue
    g = lambda a, b: (re.search(re.escape(a) + '.*?' + re.escape(b), old, re.S) or [None])[0]
    h, b, sc = g('<!-- lab-kg:head -->', '<!-- /lab-kg:head -->'), g('<!-- lab-kg:body -->', '<!-- /lab-kg:body -->'), g('<!-- lab-kg:script -->', '<!-- /lab-kg:script -->')
    if not (h and b and sc):
        continue
    new = new.replace('</head>', h + '\n</head>', 1)
    new = new.replace('<footer>', b + '\n<footer>', 1) if '<footer>' in new else new.replace('</main>', '</main>' + b, 1)
    i = new.rfind('</body>'); new = new[:i] + sc + '\n' + new[i:]
    open(p, 'w', encoding='utf-8').write(new)
    print('kg kept', rel)
