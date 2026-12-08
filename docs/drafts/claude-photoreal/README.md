# Claude — 실사풍 마감 (photo finish)

소유자가 유료 AI 이미지 생성은 쓰지 않기로 해서, 사진 없이 **코드로 실물감**을 올렸다.
공통 모듈 `generators/common/photo.py`를 세 생성기가 함께 쓴다.

| 기법 | 적용 |
|---|---|
| 원통형 음영 (가장자리 어둡게, 중앙 밝게) | 병·캔·잔(NOCTURNE), 화병·캔들·램프·그릇(MUON) |
| 정반사 하이라이트 + 반대편 림 라이트 (브랜드색) | 유리·금속은 강하게, 도자는 약하게(무광) |
| 재질 노이즈 (유리·금속·도자·종이) | 같은 오브젝트 |
| 접지 그림자 | NOCTURNE 병 |
| 필름 그레인 + 비네팅 | 세 브랜드 전 아트보드 |
| 물결 노이즈 · 수평선 연무 · 콘크리트 질감 · 유리 반사 · 창 불빛 번짐 | RANOK 바다 장면 |

`before_after.jpg` — 왼쪽 이전, 오른쪽 이번 버전.
레이아웃·카피·색은 바꾸지 않았다. 레퍼런스 디자인 요소 재구성은 GPT 시안(`gpt/photoreal-drafts`)과 비교 후 소유자가 고른다.

## GPT 실사 사진 연결 (PR #12의 5장)
- `with_gpt_photos.jpg` — NOCTURNE Main · MUON Main · SLOW SUPPER 배너 · RANOK Main
- `with_gpt_photos_pages.jpg` — RANOK 랜딩 · MUON 상세 · MUON 랜딩 윗부분
- 사진은 보드의 빈 자리에 놓고 가장자리를 부드럽게 페이드해 기존 글자와 겹치지 않게 했다.
- 아직 사진이 없는 자리(시간대 r01·r02·r04, 객실 r06·r07, NOCTURNE 개별 배너, MUON STILL·AFTERGLOW)는 실사풍 일러스트가 그대로 쓰인다.
- NOCTURNE 개별 제품 사진 6장(n02~n07): 배너는 사진 전면 배치 + 라벨 글자 코드 합성, 카드·상세·랜딩도 같은 사진 사용 (`nocturne_banners_photo.jpg`, `nocturne_pages_photo.jpg`).

## MUON · RANOK (GPT 사진 반영)
- `muon_ranok_photo.jpg` — MUON 메인·STILL·SLOW SUPPER·AFTERGLOW, RANOK 메인·카드 1~3.
- STILL / SLOW SUPPER 하단 글자 대비를 위해 아래쪽 그라데이션 추가, SLOW SUPPER 영어 문장은 접시를 피해 왼쪽 아래로.
- RANOK 카드 3은 세로 크롭에서 건물이 보이도록 초점을 왼쪽으로.
- 아직 사진 없음(그림으로 표시): m00 재촬영, m04, r05 일부, r06, r07, n01 라인업.

## 2차 (GPT fed28af 사진)
- `pages_photo_round2.jpg` — STACVORE 상세(n08 숯 클로즈업), MUON 랜딩(m06·컬렉션 3장)·상세(m04), RANOK 상세(r06·r07 객실, r09 마무리)·카드 2(r09)
- 아직 자리 없는 사진: n09, n10, r08 (넣을 자리는 레이아웃 결정 후)
- 카피 대조: 모든 캔버스에서 기존 글자 삭제 0건, 추가는 사진 위 병 라벨 글자뿐. 주류 경고문은 상세·랜딩 2곳(사진 반영 전과 동일)

## 3차 (수치·고지문)
- 미확정 수치 → `[00]% ABV`, `Aged [00] Years`, `[000]ML`. `nocturne_banners_photo.jpg`·`nocturne_pages_photo.jpg` 재생성.
- 주류 13개 아트보드 전부 하단에 고지문 한 줄(가상 브랜드 + 음주 경고).

## 4차 (GPT 13d3d6b)
- NOCTURNE 메인·카드4·랜딩 라인업 → n01 (무지 용기 위에 6종 이름을 코드 글자로, 사진 픽셀 좌표 기준). 가장자리 흐림은 사각형 마스크.
- MUON 메인 배너 → 새 m00 전체 화면(물건 왼쪽 아래, 글자는 빈 벽). 랜딩 히어로도 왼쪽 아래 기준 크롭.
- m07_grid_a~d: 상세 제품 그리드(디너 플레이트·디저트 플레이트·딥 볼·머그)와 품목이 맞지 않아 보류.
