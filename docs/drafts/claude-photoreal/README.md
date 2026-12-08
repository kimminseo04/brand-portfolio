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
