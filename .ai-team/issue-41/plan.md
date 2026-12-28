# #41 작업 계획 — MUON SLOW SUPPER 그릇 사진 20장, 흰 거친 무광 점박이 도자기로

## 1. 요청 요약
SLOW SUPPER 그릇이 나오는 사진 20장을 **같은 파일 이름·같은 크기·같은 구도**로 다시 만든다. 그릇만 연청·백자 반유광 → **따뜻한 흰색~오트밀 백토, 짙은 갈색 철분 점, 완전 무광, 거친 흙 질감, 옅은 물레 자국**으로 바꾼다. 그릇 외(캔들·화병·돌·천·조명·배경·구도)와 코드·시안은 건드리지 않는다.

## 2. 완료 기준
- [ ] 20장 모두 `assets/muon/`에 같은 이름·같은 픽셀 크기로 덮어씀 (목록은 request.md 표)
- [ ] 그릇에 연청·초록빛·유광 반사(줄무늬 하이라이트, 거울 같은 반짝임)가 하나도 없음
- [ ] 20장의 그릇 색·점 밀도·질감이 서로, 그리고 `m06_vase`와 같은 계열
- [ ] 그릇 모양·크기·비율·배치, 그릇 외 요소가 원본과 같음 (m08 단품 6장은 지금의 따뜻한 크림색 무지 배경 유지 — 순백 아님)
- [ ] 사람·손·얼굴·글자·로고·실존 브랜드 없음, 3D 렌더·광고 스튜디오 느낌 없음
- [ ] Claude가 빌드·웹·카드 내보내기로 반영하고 화면에서 확인

## 3. 분담
| 누가 | 할 일 |
|---|---|
| GPT | 20장을 원본 첨부 편집으로 다시 생성 → 같은 이름·크기로 덮어쓰기 (사진 파일만) |
| Gemini | 20장 시각 검토: 서로/m06_vase와 일치, 연청·유광 잔존 여부, 구도 유지 |
| Claude | 계획(이 문서), 크기·이름 검사(`python3 .ai-team/issue-41/check_photos.py`), `sh tools/build_all.sh` → `python3 generators/web/build.py` → `node tools/export_web_cards.js`, 최종 확인·보고 |

Claude 확인(2026-12-23): 20장 실제 픽셀 크기를 재 보니 아래 표와 모두 같음. `check_photos.py`는 이름·크기·JPEG·RGB와 "a68e881 이후 실제로 바뀌었는지"를 장마다 검사(지금은 20장 모두 크기 OK, 아직 안 바뀜).
재확인(2026-12-23 18시): `assets/muon/` 마지막 변경은 #33(dd21840)이라 GPT 사진은 아직 없음. Claude 빌드·내보내기는 사진이 들어온 뒤에 한다.
재진행(2026-12-28, 소유자 "다시 진행"): 범위 그대로(사진 20장만, 코드·시안 수정 없음). `assets/muon/` 마지막 변경은 여전히 #33(dd21840) → GPT 사진 아직 없음. 계획·프롬프트는 바꾸지 않고 4절 그대로 GPT에 다시 넘긴다.
주의: `tools/muon_set.py`는 옛 스크립트로, 돌리면 m08_set_dinner(700×600)·m09 견본을 잘라 붙인 사진으로 **덮어쓴다**. build_all.sh에 없으니 이번 작업에서는 절대 돌리지 않는다.
영상(`generators/video/render.py`)도 이 사진들을 쓴다. 사진 반영 뒤 영상 다시 렌더는 소유자에게 따로 물어본다(이번 범위 밖).

참고(Claude 확인): MUON 사진은 `tools/photo_grade.py`의 PLAN에 없어서 빌드 때 다시 그레이딩되지 않는다. 즉 GPT가 넣은 파일이 그대로 쓰인다. 그릇 문구("Speckled White 점박이 백토 · 무광", "Raw Texture 거친 흙 질감")는 이미 코드에 반영돼 있다.

## 4. GPT에게 줄 작업

### 공통 규칙
- 각 장마다 대화에 **m06_vase.jpg, m07_grid_c.jpg, 바꿀 원본** 3장을 먼저 첨부하고 "원본 편집"으로 만든다 (새로 생성 X).
- 출력은 원본과 **같은 픽셀 크기**. 다르면 원본 비율로 생성 후 정확히 리사이즈. JPEG, 같은 파일 이름.
- 주의: `m07_grid_c`의 테두리는 유약이 고여 **살짝 반짝인다**. 거기서는 **점(철분 점)의 크기·밀도·색만** 가져오고, 표면 마감은 `m06_vase`처럼 **완전 무광**으로.
- 조명 방향·색온도는 원본 그대로 두고, 그릇 위 하이라이트만 넓고 부드럽게(무광 확산) 바꾼다.
- 촛불 장면(m08_set_group 등)에서는 흰 흙이 따뜻한 빛을 받아 살짝 크림·호박빛으로 보이는 건 괜찮다. 다만 연청·초록 기운이 남거나, 장면 전체 색을 흰색으로 바꾸면 안 된다. 지금 그릇의 줄무늬 유광 하이라이트(머그·볼 표면)가 가장 잘 남는 부분이니 특히 확인.

### 공통 프롬프트 (영어로 붙여 넣기)
```
Edit the attached ORIGINAL photo. Change ONLY the ceramic tableware; keep everything else pixel-faithful:
same framing, camera angle, crop, lighting direction and colour temperature, background, linen, candles,
vase, stones, food, shadows. Keep each dish's exact shape, size, proportions, rim profile and position.
New surface for every dish: warm white to oatmeal stoneware clay body, fully MATTE unglazed-looking finish
like the attached vase (m06_vase), with scattered dark-brown iron speckles in the size and density of the
attached plate rim (m07_grid_c), a tactile slightly rough sandy clay texture, and faint throwing rings.
No celadon, no blue or green tint, no glossy glaze, no specular streaks or mirror reflections —
highlights are broad and soft. Photorealistic natural-light photograph, subtle real-camera grain.
No people, hands, faces, text, logos or brands. Not a 3D render, not a glossy ad-studio look.
Output size: [W]x[H] px.
```

### 장별 추가 지시 (공통 프롬프트 끝에 한 줄 덧붙임)
| 파일 | 크기 | 덧붙일 줄 |
|---|---|---|
| m00_main_still_life | 1254×1254 | Change only the small plate in the foreground. |
| m01_hero_still_life | 1254×1254 | Change only the small plate in the foreground. |
| m02_still_candle | 1254×1254 | Change only the small plate at the right edge. |
| m07_grid_b | 1254×1254 | Change only the small plate at the right edge. |
| m03_supper_banner | 1254×1254 | Change every dish on the table; leave the food as it is. |
| m03_supper_top | 1122×1402 | Change every dish on the table; leave the food as it is. |
| m11_supper_bright | 1254×1254 | Change every dish on the table; leave the food as it is. |
| m04_plate_macro | 1122×1402 | Macro of a dinner plate: speckles and throwing rings clearly visible, zero glaze shine. |
| m04_supper_detail | 1122×1402 | Rim macro: rough matte edge, speckles, faint rings, zero glaze shine. |
| m08_set_dinner / dessert / bowl / mug / rice / oval | 1400×1200 each | Single product on the same plain warm-cream background (not pure white) and soft shadow; outline unchanged. |
| m08_set_group | 2000×1125 | All six pieces; same candles and linen; every piece the same clay and speckle. |
| m09_glaze_ivory | 460×460 | Flat close-up swatch filling the frame: white clay with iron speckles ("Speckled White"). |
| m09_glaze_celadon | 460×460 | Flat close-up swatch: rough clay grain and faint throwing rings ("Raw Texture"), same white clay — NOT celadon. Keep the file name. |
| m20_studio_after | 1080×1350 | Change only the small dish on the table. |
| m21_supper_after | 1080×1350 | Change every dish holding the meal. |

### 하지 말 것
- 그릇 외 요소·구도 변경, 크기 변경, 새 소품 추가, 파일 이름 변경(celadon 포함)
- 코드·시안(`generators/`, `canvases/`, `web/`) 수정
- 사람·손·글자·로고, 3D 렌더 느낌, 새 카피·수치

### 넘겨줄 것
- 20장 파일(같은 이름·크기) + `gpt.md` 10줄 이내 보고: 바꾼 파일 수, 다시 만든 것, 자신 없는 장

## 5. Gemini에게 줄 작업
- 받는 것: 새 20장 + 기준 `m06_vase.jpg`, `m07_grid_c.jpg` (가능하면 원본 몇 장 비교용, 같은 공개 저장소 경로)
- 볼 것:
  1. 연청·초록빛·유광 반사가 남은 장이 있는지 (장 이름으로)
  2. 20장 사이 그릇 색(흰~오트밀)·점 밀도·질감이 서로, 그리고 m06_vase와 맞는지 — 튀는 장
  3. 원본 구도·그릇 모양·그릇 외 요소가 유지됐는지
  4. 손·글자·로고, 3D 렌더 느낌
- 돌려줄 형식: `gemini.md` 10줄 이내. 장마다 `파일명 — 통과/고침 — 이유 한 줄` (문제 있는 장만 적어도 됨)
- 결과는 관찰로만 취급, Claude가 실제 파일로 다시 확인

## 라운드 2 판정 (Claude, 2026-12-28)
- GPT 90039ae: 20장 교체. `check_photos.py` 20/20 OK(이름·크기·JPEG·RGB·변경됨). 같은 원본 3쌍(m00=m01, m02=m07_grid_b, m04 두 장)은 원래도 같은 파일이라 17컷이 맞다.
- Claude가 실제 파일 12장을 열어 봄: m00·m02·m03×2·m04·m08_group·m08_mug·m09×2·m11·m20·m21 — 그릇 모두 흰~오트밀 무광 점박이, 연청·유광 줄무늬 없음, 구도·소품 유지. m00 천·돌의 꼬불한 결은 원본에도 있던 것이라 이번 변경 아님.
- Gemini 7bcc797: APPROVE. Claude 확인과 같음 → **GPT 재작업 없음**.
- m21: 원본에 있던 오른쪽 손·소매·숟가락이 지워져 구도가 조금 바뀜("사람·손 금지" 규칙을 따름). 손이 있는 원래 구도를 원하면 소유자가 말해 주면 됨.
- 반영(빌드·web·카드 내보내기)은 이 브랜치에서 **하지 않음**: STATUS.md 4절 임시 잠금으로 `canvases/`·`web/`·`exports/cards_web/`·`assets/muon/`은 작업 C 담당. 이 사진이 review/all에 들어간 뒤 작업 C(또는 관리 세션)가 `sh tools/build_all.sh` → `python3 generators/web/build.py` → `node tools/export_web_cards.js`를 돌림. 영상 다시 렌더도 범위 밖(소유자에게 따로 물어봄).

## 6. 순서
1. GPT 20장 생성 → 2. Claude 크기·이름 검사 → 3. Gemini 검토 → 4. 필요 시 GPT 재작업(최대 2회) → 5. Claude 빌드·웹·카드 내보내기·확인 → 6. 보고
