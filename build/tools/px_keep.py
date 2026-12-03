#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""빌드 뒤 모든 페이지에 그림 픽셀 깨짐 보정 코드(px-fix v1)를 다시 넣는다.
실제 표시 배율 2배 이상인 그림만 각진 픽셀로, 나머지는 부드럽게 보인다. 빌드가 이 코드를 지우므로 빌드 뒤에 돌린다.
사용: python3 build/tools/px_keep.py"""
import glob, os
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BLOCK = '<!-- px-fix v1 --><style id="px-fix">img{image-rendering:auto!important}</style><script id="px-fix-js">(function(){var R=window.ResizeObserver;function f(i){var n=i.naturalWidth,w=i.getBoundingClientRect().width;if(!n||!w)return;var s=w*(window.devicePixelRatio||1)/n;i.style.setProperty("image-rendering",s>=1.95?"pixelated":"auto","important")}var ro=R?new R(function(es){es.forEach(function(e){f(e.target)})}):null;function a(i){if(i.__px)return;i.__px=1;i.addEventListener("load",function(){f(i)});if(ro)ro.observe(i);f(i)}function all(r){(r||document).querySelectorAll&&(r||document).querySelectorAll("img").forEach(a)}function go(){all();if(window.MutationObserver)new MutationObserver(function(ms){ms.forEach(function(m){m.addedNodes.forEach(function(n){if(n.nodeType!==1)return;if(n.tagName==="IMG")a(n);else all(n)})})}).observe(document.documentElement,{childList:true,subtree:true});window.addEventListener("resize",function(){document.querySelectorAll("img").forEach(f)})}if(document.readyState==="loading")document.addEventListener("DOMContentLoaded",go);else go()})();</script><!-- /px-fix -->'
n = 0
for p in glob.glob(os.path.join(ROOT, '*.html')) + glob.glob(os.path.join(ROOT, 'weeks', '*.html')) + glob.glob(os.path.join(ROOT, 'practice', '*.html')):
    s = open(p, encoding='utf-8').read()
    if '<!-- px-fix v1 -->' in s or '</head>' not in s:
        continue
    open(p, 'w', encoding='utf-8').write(s.replace('</head>', BLOCK + '</head>', 1)); n += 1
print('px-fix 넣음', n)
