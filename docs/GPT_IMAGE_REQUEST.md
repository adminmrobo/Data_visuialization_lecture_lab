# 강의 슬라이드실 표지 — GPT 이미지 API 요청서

5·6·7층과 14층을 **강의 슬라이드실**로 열었습니다. 지금은 코드로 그린 임시 표지가 보입니다. 아래 두 장을 OpenAI 이미지 API로 만들어 넣으면 다른 층과 같은 픽셀풍 표지가 됩니다.

| 저장 이름 | 쓰는 곳 | 등장 인물 |
|---|---|---|
| `cover_05` | 5~7주 통합 슬라이드실 `weeks/w05-07_slides.html` (5·6·7층) | 박사 · 주판봇 · 초파리 · 하루 · 모아 · X2 |
| `cover_14` | 11~14주 통합 슬라이드실 `weeks/w11-14_slides.html` (14층) | 박사 · 주판봇 · 초파리 · 하루 · 시아 · 모아 · X1 · X3 |

장면 지시문과 공통 문장(16비트 RPG 픽셀아트, 순백 배경, 글자 없음)은 `build/tools/gpt_image/prompts.json`에 있습니다.

## 1. 만들기

```bash
pip install openai pillow
export OPENAI_API_KEY=sk-...                 # 본인 키 (저장소에 올리지 않기)
python3 build/tools/gpt_image/make_covers.py --model gpt-image-2 --n 2
```

- 캐릭터 정면 그림(`build/sprites`)을 4배로 키워 참고 그림으로 함께 보냅니다(`images.edit`). 그래서 인물의 머리·옷·색이 기존 캐릭터와 맞습니다.
- 표지마다 2장씩 `incoming/cover_05_v1.png`, `_v2.png` …로 저장됩니다. 한 장만 다시 만들려면 `--only cover_14`를 붙입니다.
- 참고 그림 없이 글만으로 만들려면 `--no-refs`를 붙입니다.
- **모델 이름**은 OpenAI 문서(Image generation 가이드)에서 지금 쓸 수 있는 이름을 확인해 `--model`로 넘깁니다. 조직 인증이 필요하다는 오류가 나면 OpenAI 콘솔의 Organization 설정에서 인증을 마칩니다.
- 크기 기본값은 1536×1024(가로)입니다. 반영할 때 16:9로 가운데를 자르므로, 지시문에 위아래 12%를 비워 두라고 적어 두었습니다.

## 2. 고르고 반영하기

```bash
python3 build/tools/gpt_image/apply_covers.py incoming/cover_05_v1.png incoming/cover_14_v2.png
python3 build/build.py && python3 build/tools/i18n_keep.py && python3 build/tools/kg_keep.py
python3 build/tools/slide_floors.py
```

- `assets/img/cover_NN.webp`(1920×1080), 공유 미리보기 `og_NN.png`(1440×756), 원본 `assets/img/src/`를 만듭니다. 배경의 옅은 회색은 순백으로 정리합니다.
- 고르는 기준: 글자·숫자가 그림에 없는가 · 인물이 참고 그림과 같은가 · 머리와 발이 잘리지 않았는가 · 배경이 흰색인가.
- 마음에 드는 그림이 없으면 PNG를 그대로 보내 주세요. 반영은 제가 합니다.
