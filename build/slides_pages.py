# 강의 슬라이드실 — 5~7주(통합 덱)와 11~14주(통합 덱)의 슬라이드·노트북·데이터를 한 페이지에서 받는다
# build.py가 exec로 불러 쓴다: cover, say, face, simple_page, E, ROOT, SITE, json, os 가 전역에 있다.
# 만드는 파일: weeks/w05-07_slides.html(.zh.html), weeks/w11-14_slides.html(.zh.html)

ZH_NAMES = {'doc': '博士', 'asst': '助手 Haru', 'fly': '果蝇研究员', 'robo': '算盘宝', 'sia': '实习生 Sia', 'moa': '实习生 Moa', 'x1': 'X1', 'x2': 'X2', 'x3': 'X3'}
COLAB = 'https://colab.research.google.com/github/adminmrobo/Data_visuialization_lecture_lab/blob/main/slides/%s/dv_%s_notebook_%s.ipynb'
RAW = '../practice/data/'


def say_l(lang, who, mood, text):
    h = say(who, mood, text)
    if lang == 'zh':
        h = re.sub(r'(<span class="who w-%s">)[^<]*' % who, lambda m: m.group(1) + ZH_NAMES[who], h, count=1)
    return h


T = {
 'ko': dict(series='데이터 시각화 디자인 연구실', lang_link=('中文', 'zh'), home='건물 안내도', dl='받아 가기', parts='파트별 슬라이드', moving='움직이는 화면', how='이렇게 쓰세요',
            th=('자료', '한국어', '中文'), slides='강의 슬라이드 (PPTX)', pdf='슬라이드 PDF (바로 보기)', nb='실습 노트북', colab='Colab에서 열기', down='내려받기', data='실습 데이터 (CSV)',
            open_pdf='PDF 열기', notes='발표자 노트', click='슬라이드를 누르면 크게 보고, 발표자 노트(강의 대본)를 읽을 수 있습니다. ← → 키로 넘깁니다.',
            intro_sec='시작', explainer='이 주차의 해설 층', anim_note='슬라이드 안의 움직이는 화면은 PowerPoint 슬라이드 쇼에서 재생됩니다. 아래는 같은 화면을 미리 본 것입니다.',
            footer='글 · 안상선 ((주)M-Robo 대표) · 시리즈 「데이터 시각화 디자인 연구실」 · 라이선스 CC BY-NC 4.0 · 모든 데이터는 수업용 가상 데이터입니다.',
            close='닫기', prev='이전', next='다음', fl='층'),
 'zh': dict(series='数据可视化设计实验室', lang_link=('한국어', 'ko'), home='大楼导览', dl='下载资料', parts='各部分幻灯片', moving='动态画面', how='使用方法',
            th=('资料', '한국어', '中文'), slides='课程幻灯片 (PPTX)', pdf='幻灯片 PDF (在线查看)', nb='实操笔记本', colab='在 Colab 中打开', down='下载', data='实操数据 (CSV)',
            open_pdf='打开 PDF', notes='讲者备注', click='点击幻灯片可放大查看，并阅读讲者备注（讲课稿）。用 ← → 键翻页。',
            intro_sec='开始', explainer='本周的讲解楼层', anim_note='幻灯片中的动态画面在 PowerPoint 放映时播放。下面是同一画面的预览。',
            footer='作者 · Ahn Sangsun ((株)M-Robo 代表) · 系列「数据可视化设计实验室」 · 许可 CC BY-NC 4.0 · 所有数据均为课堂用虚拟数据。',
            close='关闭', prev='上一页', next='下一页', fl='层'),
}

DECK = {
 'w05-07': dict(
  cover='05', floors=('05', '06', '07'),
  data=['retail_sales_2025', 'marketing_funnel_2025'],
  links={},
  banners={1: 'part_05', 2: 'part_06', 3: 'part_07'},
  gifcap={'ko': {'g_3d.gif': 'RFM 고객 공간 — 3D 산점도를 돌려 본다 (6주)', 'g_anim.gif': '월별 채널 매출 — animation_frame 재생 (6주)', 'g_dash.gif': '채널 버튼으로 바뀌는 2×2 대시보드 (6~7주)'},
          'zh': {'g_3d.gif': 'RFM 客户空间 — 旋转 3D 散点图 (第6周)', 'g_anim.gif': '各月渠道销售额 — animation_frame 播放 (第6周)', 'g_dash.gif': '用渠道按钮切换的 2×2 仪表板 (第6~7周)'}},
  ko=dict(title='5~7층 강의 슬라이드실 — 리테일 패턴 · Plotly · AI Studio 스토리텔링',
          kicker='데이터시각화 · 5 · 6 · 7주차 통합 실습 슬라이드',
          h1='패턴을 찾고, 움직이게 하고, 결론까지 쓴다',
          q='“매출이 왜 떨어졌어?” — 차트 한 장으로 답할 수 있을까?',
          intro='5층(마케팅·리테일 패턴), 6층(Plotly 인터랙티브 차트), 7층(Google AI Studio 스토리텔링·결론 자동화)을 한 벌의 강의 슬라이드로 엮었습니다. 연구소 식구들의 대화로 시작해, 생성 AI에게 묻고 받은 코드를 Colab에 그대로 붙여넣어 실행합니다. Plotly는 처음 써 보는 사람 기준으로 설치부터 버튼·애니메이션·3D까지 설명합니다.',
          kpis=[('52장', '3개 파트 · 발표자 노트 포함'), ('20셀', '복사해 바로 실행하는 코드'), ('2개', '실습 데이터 (리테일·마케팅 퍼널)'), ('한·中', '슬라이드와 노트북 두 언어')],
          talk=[('doc', 'front', '5층에서 패턴을 찾고, 6층에서 차트를 움직이게 하고, 7층에서 결론 문장까지 씁니다. 세 층이 한 벌의 슬라이드예요.'),
                ('robo', 'coin', '숫자를 많이 넣을수록 좋은 보고서 아니야?'),
                ('fly', 'point', '보고서에 들어간 숫자가 데이터에 없으면? 7층에서는 AI가 지어낸 숫자를 잡아내는 법도 배워.')],
          parts=[('PART 1 · 5주 — 마케팅·리테일 패턴 분석', '채널·요일·월별로 매출을 쪼개 보고, 퍼널에서 어디서 빠지는지 찾습니다.'),
                 ('PART 2 · 6주 — Plotly 인터랙티브 차트', '처음 쓰는 Plotly: 마우스 올리기, 버튼, 애니메이션, 3D 고객 공간, 2×2 대시보드까지.'),
                 ('PART 3 · 7주 — Google AI Studio 스토리텔링·결론 자동화', '차트에서 결론 세 문장을 뽑고, 숫자를 지어낸 결론을 잡아내는 확인 절차를 만듭니다.')],
          how=[('수업 전', 'PDF로 오늘 파트의 슬라이드를 훑어보고, 노트북을 Colab에서 열어 둡니다.'), ('수업 중', '슬라이드의 코드 셀 번호(c00~c19)와 같은 셀을 노트북에서 Shift+Enter로 실행합니다.'), ('수업 뒤', '자기 데이터로 프롬프트의 [데이터] 자리만 바꿔 다시 돌려 봅니다.')]),
  zh=dict(title='5~7层 课程幻灯片室 — 零售模式 · Plotly · AI Studio 讲故事',
          kicker='数据可视化 · 第5 · 6 · 7周 综合实操幻灯片',
          h1='找出模式，让图表动起来，一直写到结论',
          q='“销售额为什么下降了？” — 一张图能回答吗？',
          intro='把第5层（营销·零售模式）、第6层（Plotly 交互图表）、第7层（Google AI Studio 讲故事·结论自动化）编成一套课程幻灯片。从研究所成员们的对话开始，向生成式 AI 提问，把拿到的代码直接粘贴到 Colab 运行。Plotly 以第一次使用的人为准，从安装讲到按钮·动画·3D。',
          kpis=[('52 页', '3 个部分 · 含讲者备注'), ('20 个单元', '复制即可运行的代码'), ('2 个', '实操数据（零售·营销漏斗）'), ('韩·中', '幻灯片和笔记本两种语言')],
          talk=[('doc', 'front', '第5层找模式，第6层让图表动起来，第7层写出结论句。三层是一套幻灯片。'),
                ('robo', 'coin', '数字放得越多，报告不就越好吗？'),
                ('fly', 'point', '如果报告里的数字数据里根本没有呢？第7层还要学会抓出 AI 编造的数字。')],
          parts=[('PART 1 · 第5周 — 营销·零售模式分析', '按渠道·星期·月份拆分销售额，找出漏斗在哪里流失。'),
                 ('PART 2 · 第6周 — Plotly 交互图表', '第一次用 Plotly：悬停、按钮、动画、3D 客户空间、2×2 仪表板。'),
                 ('PART 3 · 第7周 — Google AI Studio 讲故事·结论自动化', '从图表中提炼三句结论，并建立抓出编造数字的检查步骤。')],
          how=[('课前', '用 PDF 浏览今天部分的幻灯片，在 Colab 中打开笔记本。'), ('课中', '在笔记本中用 Shift+Enter 运行与幻灯片代码单元编号（c00~c19）相同的单元。'), ('课后', '只把提示词中的[数据]部分换成自己的数据，再运行一次。')])),
 'w11-14': dict(
  cover='14', floors=('14',),
  data=['traffic_hourly_2025', 'deliveries_2025', 'hospital_visits_2025', 'health_daily_2025', 'payments_2025', 'cafe_orders_2025', 'deliveries_raw_2025'],
  links={1: 'w11', 2: 'w12', 3: 'w13'},
  banners={1: 'cover_11', 2: 'cover_12', 3: 'cover_13', 4: 'part_14'},
  gifcap={'ko': {'g_3d.gif': '요일 × 시간 × 통행량 3D 지형 (11주 보너스)', 'g_anim.gif': '하루 24시간 구간별 통행량 재생 (11주 보너스)', 'g_hosp.gif': '진료과 버튼으로 바뀌는 병원 대시보드 (12주)', 'g_dash.gif': '거점 드롭다운으로 바뀌는 배송 대시보드 (14주)'},
          'zh': {'g_3d.gif': '星期 × 小时 × 通行量 3D 地形 (第11周加分)', 'g_anim.gif': '一天 24 小时各路段通行量播放 (第11周加分)', 'g_hosp.gif': '用科室按钮切换的医院仪表板 (第12周)', 'g_dash.gif': '用枢纽下拉菜单切换的配送仪表板 (第14周)'}},
  ko=dict(title='14층 강의 슬라이드실 — 11~14주 이어 묻기 · AI Studio 대시보드 · 데이터 파이프라인',
          kicker='데이터시각화 · 11 · 12 · 13 · 14주차 통합 실습 슬라이드',
          h1='이어 묻고, 판을 짜고, 파이프라인으로 완성한다',
          q='“어디서, 왜, 무엇부터?” — 차트 하나로는 답이 안 나올 때',
          intro='11층(스마트시티·물류 이어 묻기), 12층(AI Studio 산업별 대시보드), 13층(Qwen 따라하기), 14층(종합 실습 — 데이터 파이프라인과 대시보드)을 한 벌의 슬라이드로 엮었습니다. 14주 종합 실습은 이 슬라이드실이 해설 층을 대신합니다. 프롬프트는 Qwen Chat·AI Studio에 그대로 붙여넣고, 코드는 Colab에 그대로 붙여넣어 실행합니다.',
          kpis=[('53장', '4개 파트 · 발표자 노트 포함'), ('18개', '복사용 프롬프트 (Qwen · AI Studio)'), ('8셀', '3D 지형 · 애니메이션 · 동적 대시보드 · 파이프라인'), ('7개', '실습 데이터 · 한·中 두 언어')],
          talk=[('doc', 'front', '15주 쇼케이스까지 남은 건 네 주. 이어 묻기 → 판 짜기 → 혼자 반복 → 파이프라인 순서로 갑니다.'),
                ('robo', 'happy', '차트 하나 잘 뽑으면 발표 끝 아니야?'),
                ('fly', 'arms', '차트 하나로는 ‘어디서, 왜, 무엇부터’에 답 못 해. 그리고 원자료부터 정제해야 숫자가 맞아.')],
          parts=[('PART 1 · 11주 — 스마트시티·물류 이어 묻기', '알림 한 줄을 언제·어디서·얼마나로 나누고 P1~P5로 다섯 번 이어 묻습니다. 보너스: 3D 지형, 24시간 애니메이션.'),
                 ('PART 2 · 12주 — AI Studio 산업별 대시보드', '차트 셋 · 필터 하나 · 답하는 제목 하나. 헬스케어·의료·핀테크 판을 S1~S3으로 짭니다.'),
                 ('PART 3 · 13주 — Qwen 따라하기 (카페)', '좋은 차트 다섯 조건을 [조건]에 그대로 쓰고, 건수와 금액으로 바뀌는 1위를 직접 확인합니다.'),
                 ('PART 4 · 14주 — 데이터 파이프라인·대시보드 완성', '수집 → 정제 → 가공·시각화 → 대시보드 → 공유. 지저분한 원자료를 다섯 단계 코드로 팀 보고서 한 파일까지.')],
          how=[('수업 전', 'PDF로 오늘 파트를 훑어보고, 데이터 7개와 노트북을 준비합니다.'), ('수업 중', '11~13주는 노트북의 프롬프트 상자를 복사해 Qwen·AI Studio에 붙여넣고, 14주는 k01~k05 셀을 차례로 실행합니다.'), ('15주 준비', 'k01~k05에서 파일 이름과 열 이름만 팀 데이터로 바꿔 team_report.html을 만듭니다.')]),
  zh=dict(title='14层 课程幻灯片室 — 第11~14周 连续追问 · AI Studio 仪表板 · 数据管道',
          kicker='数据可视化 · 第11 · 12 · 13 · 14周 综合实操幻灯片',
          h1='连续追问，搭建看板，用数据管道完成',
          q='“在哪里、为什么、先做什么？” — 一张图答不出来的时候',
          intro='把第11层（智慧城市·物流连续追问）、第12层（AI Studio 行业仪表板）、第13层（跟着 Qwen 做）、第14层（综合实操 — 数据管道与仪表板）编成一套幻灯片。第14周综合实操由这个幻灯片室代替讲解楼层。提示词直接粘贴到 Qwen Chat·AI Studio，代码直接粘贴到 Colab 运行。',
          kpis=[('53 页', '4 个部分 · 含讲者备注'), ('18 条', '复制用提示词 (Qwen · AI Studio)'), ('8 个单元', '3D 地形 · 动画 · 动态仪表板 · 数据管道'), ('7 个', '实操数据 · 韩·中两种语言')],
          talk=[('doc', 'front', '离第15周展示会还剩四周。按 连续追问 → 搭建看板 → 独立重复 → 数据管道 的顺序来。'),
                ('robo', 'happy', '做好一张图，汇报不就结束了吗？'),
                ('fly', 'arms', '一张图回答不了“在哪里、为什么、先做什么”。而且要先把原始数据清洗干净，数字才对。')],
          parts=[('PART 1 · 第11周 — 智慧城市·物流连续追问', '把一条警报拆成何时·何地·多少，用 P1~P5 连续追问五次。加分：3D 地形、24 小时动画。'),
                 ('PART 2 · 第12周 — AI Studio 行业仪表板', '三张图表 · 一个筛选器 · 一个回答问题的标题。用 S1~S3 搭建健康管理·医疗·金融科技看板。'),
                 ('PART 3 · 第13周 — 跟着 Qwen 做（咖啡馆）', '把好图表的五个条件直接写进[条件]，亲手确认按件数和按金额第一名不同。'),
                 ('PART 4 · 第14周 — 完成数据管道·仪表板', '收集 → 清洗 → 加工·可视化 → 仪表板 → 分享。用五步代码把杂乱的原始数据做成一个团队报告文件。')],
          how=[('课前', '用 PDF 浏览今天的部分，准备好 7 个数据和笔记本。'), ('课中', '第11~13周复制笔记本里的提示词框粘贴到 Qwen·AI Studio；第14周依次运行 k01~k05 单元。'), ('第15周准备', '在 k01~k05 中只把文件名和列名换成团队数据，生成 team_report.html。')])),
}

LB_CSS = '''.sgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px;margin:14px 0 6px}
.sgrid button{all:unset;cursor:zoom-in;display:block;border:1px solid #d9e2ea;border-radius:10px;overflow:hidden;background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.06)}
.sgrid button:focus-visible{outline:3px solid #0b7a86}.sgrid img{display:block;width:100%;height:auto}.sgrid span{display:block;font-size:12px;color:#5b6874;padding:5px 8px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.dlt td a{margin-right:10px;white-space:nowrap}.gifs{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:14px}.gifs figure{margin:0;border:1px solid #d9e2ea;border-radius:10px;padding:8px;background:#fff}.gifs img{width:100%;height:auto;display:block}.gifs figcaption{font-size:13px;color:#5b6874;margin-top:6px}
#lb{position:fixed;inset:0;background:rgba(10,20,30,.86);z-index:9990;display:none;align-items:center;justify-content:center;padding:16px}#lb.on{display:flex}
#lb .box{background:#fff;border-radius:12px;max-width:1100px;width:100%;max-height:96vh;overflow:auto;padding:12px}#lb img{width:100%;height:auto;border-radius:6px;border:1px solid #e3e8ee}
#lb .bar{display:flex;gap:8px;align-items:center;margin:8px 0}#lb .bar b{flex:1;font-size:14px}#lb .nt{font-size:14.5px;line-height:1.7;color:#2a2f3a;background:#f4f7fb;border-radius:8px;padding:10px 12px;white-space:pre-wrap}
.floorlink{display:inline-block;margin:4px 8px 0 0;font-size:14px}.pban{margin:10px 0 14px}.pban img{display:block;width:min(100%,760px);height:auto;border-radius:12px;border:1px solid #e3e8ee}'''

LB_JS = '''(function(){var D=window.SLIDES,lb=document.getElementById('lb'),im=lb.querySelector('img'),nt=lb.querySelector('.nt'),hd=lb.querySelector('.bar b'),i=0;
function show(k){i=(k+D.n)%D.n;im.src=D.dir+'s'+String(i+1).padStart(2,'0')+'.webp';hd.textContent=(i+1)+' / '+D.n+' · '+(D.t[i]||'');nt.textContent=D.notes[i]||'';lb.classList.add('on');}
document.querySelectorAll('.sgrid button').forEach(function(b){b.addEventListener('click',function(){show(+b.dataset.i)})});
lb.querySelector('.x').onclick=function(){lb.classList.remove('on')};lb.querySelector('.p').onclick=function(){show(i-1)};lb.querySelector('.n').onclick=function(){show(i+1)};
lb.addEventListener('click',function(e){if(e.target===lb)lb.classList.remove('on')});
document.addEventListener('keydown',function(e){if(!lb.classList.contains('on'))return;if(e.key==='Escape')lb.classList.remove('on');if(e.key==='ArrowLeft')show(i-1);if(e.key==='ArrowRight')show(i+1);});})();'''


def slides_page(key, lang, M, explainers):
    D, t, L = DECK[key], T[lang], DECK[key][lang]
    m = M[key][lang]
    base = '../slides/%s/' % key
    suf = '.zh' if lang == 'zh' else ''
    other = 'w%s_slides%s.html' % (key[1:], '' if lang == 'zh' else '.zh')
    nav = ('<nav class="top"><a class="brand" href="../index%s.html"><span class="hex">DV</span>%s</a><div class="links"><a href="#download">%s</a><a href="#parts">%s</a><a href="#moving">%s</a><a href="#how">%s</a><a href="%s" hreflang="%s">%s</a></div></nav>') % (
        suf, t['series'], t['dl'], t['parts'], t['moving'], t['how'], other, t['lang_link'][1], t['lang_link'][0])
    chip = ('%s층 · 강의 슬라이드실' % '·'.join(str(int(f)) for f in range(int(key[1:3]), int(key[4:6]) + 1))) if lang == 'ko' else ('%s层 · 课程幻灯片室' % '·'.join(str(f) for f in range(int(key[1:3]), int(key[4:6]) + 1)))
    cov = cover(D['cover'], L['title'], chip, '../', (('doc', 'front'), ('asst', 'smile'), ('fly', 'point'), ('robo', 'smile')))
    if lang == 'zh':
        cov = cov.replace(SERIES, t['series'])
    hero = '<header class="hero"><div class="wrap"><div class="kicker">%s</div><h1>%s</h1><p class="question">%s</p><p>%s</p><section class="kpis">%s</section><div class="talk">%s</div></div></header>' % (
        E(L['kicker']), E(L['h1']), E(L['q']), E(L['intro']),
        ''.join('<div><b>%s</b><span>%s</span></div>' % (E(a), E(b)) for a, b in L['kpis']),
        ''.join(say_l(lang, w, mo, x) for w, mo, x in L['talk']))
    nbname = lambda l: DECK[key]['ko' if l == 'ko' else 'zh']
    rows = [
        (t['slides'], ''.join('<td><a href="%sdv_%s_%s.pptx" download="%s.pptx">%s</a></td>' % (base, key, l, M[key][l]['base'], t['down']) for l in ('ko', 'zh'))),
        (t['pdf'], ''.join('<td><a href="%sdv_%s_%s.pdf" target="_blank" rel="noopener">%s</a><a href="%sdv_%s_%s.pdf" download="%s.pdf">%s</a></td>' % (base, key, l, t['open_pdf'], base, key, l, M[key][l]['base'], t['down']) for l in ('ko', 'zh'))),
        (t['nb'], ''.join('<td><a href="%s" target="_blank" rel="noopener">%s</a><a href="%sdv_%s_notebook_%s.ipynb" download="%s">%s</a></td>' % (COLAB % (key, key, l), t['colab'], base, key, l, M[key][l]['nb'], t['down']) for l in ('ko', 'zh'))),
        (t['data'], ''.join('<td>%s</td>' % ' '.join('<a href="%s%s%s.csv" download>%s%s.csv</a>' % (RAW, f, '' if l == 'ko' else '_zh', f, '' if l == 'ko' else '_zh') for f in D['data']) for l in ('ko', 'zh'))),
    ]
    dl = '<section class="level" id="download"><div class="wrap"><h2>%s</h2><div class="tbl dlt"><table><thead><tr><th>%s</th><th>%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table></div></div></section>' % (
        t['dl'], t['th'][0], t['th'][1], t['th'][2], ''.join('<tr><td><b>%s</b></td>%s</tr>' % (a, b) for a, b in rows))
    secs = m['sections']
    imgdir = '%simg/%s/' % (base, lang)

    def grid(start, count):
        return '<div class="sgrid">%s</div>' % ''.join(
            '<button type="button" data-i="%d" aria-label="%d"><img src="%ss%02d.webp" loading="lazy" width="1280" height="720" alt="%s"><span>%d · %s</span></button>' % (
                i - 1, i, imgdir, i, E(m['titles'][i - 1][:80]), i, E(m['titles'][i - 1][:40])) for i in range(start, start + count))
    parts = ['<section class="level" id="parts"><div class="wrap"><h2>%s</h2><p style="font-size:14px;color:#5b6874">%s</p><h3 id="intro">%s</h3>%s</div></section>' % (
        t['parts'], t['click'], t['intro_sec'], grid(secs[0][1], secs[0][2]))]
    for j, (nm, st, cnt) in enumerate(secs[1:], 1):
        ttl, desc = L['parts'][j - 1]
        fl = ''
        if j in D['links'] and D['links'][j] in explainers:
            fl = '<a class="floorlink" href="%s">→ %s: %s</a>' % (explainers[D['links'][j]].replace('.html', suf + '.html'), t['explainer'], E(ttl.split('—')[0].strip()))
        bn = D.get('banners', {}).get(j)
        ban = ('<figure class="pban"><img src="../assets/img/%s.webp" width="1920" height="1080" loading="lazy" alt="%s"></figure>' % (bn, E(ttl))) if bn and os.path.exists(os.path.join(ROOT, 'assets', 'img', bn + '.webp')) else ''
        parts.append('<section class="level" id="part%d"><div class="wrap"><h2>%s</h2>%s<p>%s</p>%s%s</div></section>' % (j, E(ttl), ban, E(desc), fl, grid(st, cnt)))
    gifs = '<section class="level" id="moving"><div class="wrap"><h2>%s</h2><p>%s</p><div class="gifs">%s</div></div></section>' % (
        t['moving'], t['anim_note'], ''.join('<figure><img src="%sgif/%s/%s" loading="lazy" alt="%s"><figcaption>%s</figcaption></figure>' % (base, lang, g, E(D['gifcap'][lang].get(g, g)), E(D['gifcap'][lang].get(g, g))) for g in m['gifs']))
    how = '<section class="level" id="how"><div class="wrap"><h2>%s</h2><div class="steps">%s</div></div></section>' % (
        t['how'], ''.join('<div><span class="n">%d</span><b>%s</b>%s</div>' % (i + 1, E(a), E(b)) for i, (a, b) in enumerate(L['how'])))
    foot = '<footer><div class="wrap"><p>%s · <a href="https://github.com/adminmrobo/Data_visuialization_lecture_lab">GitHub</a></p></div></footer>' % t['footer']
    lb = '<div id="lb" role="dialog" aria-modal="true"><div class="box"><div class="bar"><b></b><button class="bt p" type="button">%s</button><button class="bt n" type="button">%s</button><button class="bt x" type="button">%s</button></div><img alt=""><h4 style="margin:10px 0 6px">%s</h4><div class="nt"></div></div></div>' % (t['prev'], t['next'], t['close'], t['notes'])
    full = nav + cov + '<main id="top">' + hero + dl + ''.join(parts) + gifs + how + '</main>' + foot + lb
    data = {'dir': imgdir, 'n': m['n'], 't': m['titles'], 'notes': m['notes']}
    doc = simple_page(L['title'], L['intro'][:150], full, full, '../', SITE + 'assets/img/og_%s.png' % D['cover'])
    doc = doc.replace('</style></head>', LB_CSS + '</style></head>', 1)
    doc = doc.replace('</body>', '<script>window.SLIDES=%s;%s</script></body>' % (json.dumps(data, ensure_ascii=False).replace('</', '<\\/'), LB_JS))
    if lang == 'zh':
        doc = doc.replace('<html lang="ko">', '<html lang="zh-CN">', 1)
    return doc


def build_slides(explainers):
    M = json.load(open(os.path.join(ROOT, 'slides', 'meta.json'), encoding='utf-8'))
    out = []
    for key in DECK:
        for lang in ('ko', 'zh'):
            fn = 'w%s_slides%s.html' % (key[1:], '.zh' if lang == 'zh' else '')
            doc = slides_page(key, lang, M, explainers)
            open(os.path.join(ROOT, 'weeks', fn), 'w', encoding='utf-8').write(doc)
            out.append('weeks/' + fn)
    return out
