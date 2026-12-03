# 강의 슬라이드실 그림 — GPT 이미지 API 요청서

5·6·7층과 14층 강의 슬라이드실의 그림 6장을 OpenAI 이미지 API로 만듭니다. 방식은 생성편 GPT 꾸러미와 같습니다:
`jobs.jsonl`(그림마다 지시문·짧은 판·참고 그림) + `gpt_images.py`(이어 만들기·예산 멈춤·막힘 시 짧은 판 재시도) + `refs/`(캐릭터 시트).

| 키 | 쓰는 곳 |
|---|---|
| `cover_05` | 5~7주 통합 슬라이드실 표지 (`weeks/w05-07_slides.html`) |
| `cover_14` | 11~14주 통합 슬라이드실 표지 (`weeks/w11-14_slides.html`) |
| `part_05` · `part_06` · `part_07` | 5~7주 슬라이드실 PART 1·2·3 머리 그림 |
| `part_14` | 11~14주 슬라이드실 PART 4 머리 그림 (PART 1~3은 11·12·13층 표지를 씀) |

- 꾸러미의 스크립트와 작업 목록은 `build/tools/gpt_image/package/`에 있습니다. **캐릭터 시트(refs/)는 비공개 자료라 저장소에 넣지 않습니다.** 꾸러미 zip은 따로 전달합니다.
- 실행: `python gpt_images.py . --dry-run` → `--limit 1` → `--budget 3`. 결과는 `out/<키>.webp`.
- 반영: `python3 build/tools/gpt_image/apply_covers.py out/*.webp` 뒤 빌드
  (`build.py` → `i18n_keep.py` → `kg_keep.py` → `slide_floors.py` → `px_keep.py`).
