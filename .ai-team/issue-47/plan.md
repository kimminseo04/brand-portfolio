# #47 MUON 신규 3종 · 제품 사진과 컬렉션 반영 — 작업 계획 (Claude, 라운드 1)

## 목표 (한 줄)
소유자가 승인한 MUON 신규 3종(다용도 트레이·인센스 홀더·수저받침)의 단독 컷과 사용 컷 6장을 만들고, MUON 웹 컬렉션에 분류별로 넣는다.

## 완료 기준
- [x] 새 사진 6장이 `assets/muon/`에 있음 (아래 경로·규격). 기존 파일과 #41 사진은 덮어쓰지 않음 — 라운드 2에서 사용 컷 2장 수정 끝
- [x] `generators/web/muon.py`에 `OBJECTS`·`objects()` 추가. 컬렉션 세 라인 카드 아래에 붙음. 사진 두 장이 다 있는 제품만 보이고, 사진이 없으면 지금 페이지와 똑같음
- [x] `generators/web/build.py` 실행 → `web/muon/index.html`에 3종 카드, `web/img/muon/m28~m30_*`(원본+`-s`) 12개 생성 (라운드 3)
- [ ] 데스크톱(1440)·태블릿(900)·모바일(390) 화면 확인 — **브라우저 실행이 막혀 못 함**. HTML·CSS로만 확인: 경로 12개 존재, 수저받침만 `slow-supper.html` 링크, 카피는 한글 이름 + `[00]`
- [x] Gemini 재검토 APPROVE (다만 컷별 OK/고침 형식과 수저 걸침 질문 답은 없음 → Claude가 직접 확인)
- [ ] 별도 PR (`ai/issue-47` → `review/all`)에 사진·코드·검토를 모으고, 병합 전 소유자 검토
- 지키는 것: 기존 식기·4P 세트·확정 카피·화병 그대로. 테이블 매트·쿠션 커버 없음. 가격·크기·정식 영문명은 `[00]`

## 웹 반영 방식 (구현됨, 실행 전)
- 위치: `/02 COLLECTION` 세 라인 카드(STILL·SLOW SUPPER·AFTERGLOW) 바로 아래. 세 라인 카드와 부제 "세 가지 라인"은 그대로 둠
- 분류 줄 두 개: `HOME OBJECT · 홈 오브제`(트레이, 인센스 홀더), `SLOW SUPPER · 테이블 소품`(수저받침)
- 카드: 단독 컷(4:5). 마우스를 올리면 사용 컷으로 바뀜(기존 라인 카드와 같은 방식). 터치 화면에서는 두 컷을 나란히 보여 줌
- 글: 한글 이름 + "무광 백토 · 크기 [00]" + "[00]원". 새 영문 카피 없음
- 링크: 수저받침 카드만 `slow-supper.html`로. 트레이·인센스는 상세 페이지가 없어서 링크 없음

## 사진 경로와 규격 (GPT)
| 파일 | 제품 | 컷 | 장면 |
|---|---|---|---|
| `assets/muon/m28_tray_solo.jpg` | 다용도 트레이 | 단독 | 따뜻한 회백색 바탕, 살짝 위에서 본 3/4 각도. 낮고 길쭉한 직사각 트레이(모서리 둥글게, 낮은 테두리) |
| `assets/muon/m28_tray_use.jpg` | 다용도 트레이 | 사용 | 현관 원목 선반 위. 열쇠 하나, 작은 접힌 리넨 손수건 정도만. 저녁 측면광 |
| `assets/muon/m29_incense_solo.jpg` | 인센스 홀더 | 단독 | 낮은 원반(또는 길쭉한 판) 위 작은 구멍 하나, 스틱 1개 꽂힘(불 안 붙임). 재받이 면이 보이는 각도 |
| `assets/muon/m29_incense_use.jpg` | 인센스 홀더 | 사용 | 거실 낮은 선반. 같은 홀더, 스틱에 불이 붙어 연기 한 줄, 받침 면에 재 약간 |
| `assets/muon/m30_rest_solo.jpg` | 수저받침 | 단독 | 손으로 빚은 작은 누운 형태(가운데 살짝 오목). 손자국이 보이는 가장자리 |
| `assets/muon/m30_rest_use.jpg` | 수저받침 | 사용 | 1인 식탁. 같은 수저받침에 수저 한 벌, 옆에 흰 무광 SLOW SUPPER 밥공기·그릇 일부만 |

- 공통: **1600×2000 (4:5) JPEG**, sRGB, 품질 85 안팎, 600KB 이하. 제품은 가운데 정사각 영역 안에(1:1·모바일 크롭 대비), 위아래 여백 넉넉히
- 소재: 따뜻한 흰색·오트밀 톤의 거친 무광 백토, 은은한 철분 점(검은 깨 같은 점). 유약 광택 없음. 참고 `assets/muon/m06_vase.jpg`, `m07_grid_c.jpg`
- 빛: 기존 MUON처럼 한쪽에서 오는 부드러운 자연광, 차분한 그림자, 넓은 여백. 단독 컷 바탕은 MUON 바탕색(#E7E3DB) 근처
- 같은 제품은 단독·사용 컷에서 모양·크기 비율·색·철분 점이 같아야 함
- 금지: 글자, 워터마크, 로고, 사람(손 포함), 실존 브랜드 물건, 크리스마스 소품, 제3자 사진 합성
- 기록: `.ai-team/issue-47/image-log.md`에 파일마다 만든 도구, 프롬프트, 원본 파일 이름, 고친 내용, 쓰는 곳(`web/muon/index.html` 컬렉션)을 적기

### 프롬프트 초안 (GPT가 다듬어도 됨, 영어 = 도구 입력용)
- 공통 앞부분: `Product photograph, rough matte white stoneware with warm oatmeal tone and faint iron speckles, no glaze shine, soft single-side daylight, calm shadows, generous negative space, muted warm-grey background, 4:5 vertical, no text, no logo, no watermark, no people, no hands.`
  (거친 무광 백토, 따뜻한 오트밀 톤, 은은한 철분 점, 광택 없음, 한쪽 자연광, 넓은 여백, 4:5 세로, 글자·로고·워터마크·사람·손 없음)
- 트레이 단독: `A low, long rectangular ceramic tray with softly rounded corners and a short rim, three-quarter view from slightly above, centred.` (낮고 길쭉한 직사각 트레이, 둥근 모서리, 낮은 테두리, 약간 위 3/4 각도)
- 트레이 사용: `The same tray on an oak entryway shelf holding one plain key and a folded linen handkerchief, evening side light.` (현관 원목 선반, 열쇠 하나와 접힌 리넨 손수건, 저녁 측면광)
- 인센스 단독: `A small low ceramic incense holder with one hole and a wide ash-catching surface, one unlit incense stick standing in it.` (구멍 하나, 넓은 재받이 면, 불 안 붙은 스틱 하나)
- 인센스 사용: `The same holder on a low living-room shelf, the stick lit with a thin single line of smoke, a little ash on the surface.` (거실 낮은 선반, 연기 한 줄, 재 약간)
- 수저받침 단독: `A small hand-pinched ceramic chopstick-and-spoon rest, gently concave in the middle, visible finger-pressed edges.` (손으로 빚은 작은 수저받침, 가운데 오목, 손으로 누른 가장자리)
- 수저받침 사용: `The same rest on a table set for one, holding a spoon and chopsticks, beside part of a white matte rice bowl and plate.` (1인 식탁, 수저 한 벌, 흰 무광 밥공기·접시 일부)

## 역할
- **Claude**: 기획, 규격·경로, `generators/web/muon.py` 반영, 생성·화면 확인(실행 권한 있을 때), 소유자 확인 목록, PR
- **GPT**: 사진 6장 제작·기록, Claude 코드 검토, 고칠 점 제안
- **Gemini**: 실제 사진 6장을 열어 컷별 검토

## Gemini에게 볼 것 (컷마다 OK / 고침 / 미확인)
1. 무광 질감: 광택·반사 없이 거친 백토로 보이는가
2. 색: 따뜻한 흰색·오트밀 톤, 철분 점이 은은한가 (`m06_vase.jpg`·`m07_grid_c.jpg`와 비교)
3. 형태 일관성: 단독 ↔ 사용 컷이 같은 제품인가 (모양·비율·구멍 위치·테두리)
4. 사용 장면: 트레이=현관/거실, 인센스=스틱 구조와 재받이가 보임, 수저받침=1인 식탁
5. 금지 요소: 글자·워터마크·로고·사람·손·실존 브랜드
6. 모바일 크롭: 4:5 카드와 가운데 1:1로 잘랐을 때 제품이 잘리지 않는가
- 파일을 열 수 없으면 추측하지 말고 "미확인"으로 적기

## 라운드 2 할 일 (Claude가 라운드 1 결과를 확인한 뒤 정함)
- 확인한 것: 사진 6장 모두 있음. 단독↔사용 컷 형태 일치, 무광 질감, 글자·사람 없음, 가운데 1:1 크롭 안전 — 직접 열어 봄
- 고친 것 (Claude): 터치 CSS `@media(hover:none)`에 `.obj .ph .use` 추가 (GPT·Gemini 지적 맞음). 빌드·화면 확인은 실행 권한이 막혀 아직
- **GPT**: `m28_tray_use`(화병+가지, 라탄 바구니)와 `m29_incense_use`(둥근 화병, 아래 그릇)에서 **다른 세라믹 기물(화병·그릇)을 빼기**. MUON 신제품이나 기존 화병으로 잘못 읽힘. 기획은 트레이=열쇠+손수건만. 식물·책·천은 남겨도 됨. 같은 파일 이름으로 덮어쓰고 image-log.md에 수정 기록
- **GPT (선택)**: 원본이 788×985를 2배 키운 것이라 조금 흐림. 가능하면 컷별로 4:5 단독 생성(1024×1280 이상)으로 다시 뽑기. 안 되면 지금 해상도 유지
- **Gemini**: 수정본 2장을 다시 열고 ① 다른 세라믹 기물이 남았는지 ② 철분 점 색(지금 트레이는 주황빛)이 `m06_vase`와 맞는지 ③ 수저받침 사용 컷에서 수저가 받침 위에 실제로 걸쳐 보이는지 컷마다 OK/고침/미확인으로 적기. 일반적인 칭찬 말고 파일별 관찰만

## 라운드 3 결과 (Claude, 2026-12-28)
- 수정본 직접 확인: `m28_tray_use` 열쇠+손수건만, `m29_incense_use` 홀더·스틱·연기·재만 남음. 다른 세라믹 없음. 글자·사람 없음
- 수저받침 사용 컷: 숟가락 목과 젓가락이 받침 위를 가로질러 걸쳐 있음 → OK
- 사소한 차이(고치지 않음): 트레이 단독 컷 철분 점이 사용 컷보다 주황빛. 인센스 사용 컷 점이 단독보다 굵음. 같은 제품으로 읽히는 수준
- 남은 일: 실제 브라우저로 390·900·1440 화면 확인(터치에서 두 컷 나란히, 데스크톱 마우스 올리면 사용 컷), PR(`ai/issue-47` → `review/all`), 소유자 검토

## 소유자 확인 (나중에)
- 정식 영문 이름 후보 (지금은 한글 이름만 씀)
  - 트레이: `LEDGE` (선반 끝, 물건이 잠시 머무는 곳) / `REST TRAY` (쉬어 가는 트레이) / `HOLD` (붙잡아 두는 것)
  - 인센스: `EMBER` (남은 불씨) / `TRACE` (흔적) / `HAZE` (옅은 연기)
  - 수저받침: `PAUSE` (잠깐 멈춤) / `LITTLE REST` (작은 쉼) / `SLOW SUPPER REST` (슬로 서퍼 수저받침)
- 가격·크기 (`docs/FACTS.md`에 들어오면 `[00]` 교체)
- 화병을 컬렉션 홈 오브제 줄에 같이 넣을지 (지금은 ABOUT 사진으로만 있음, 이번엔 안 바꿈)
