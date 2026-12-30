# #36 MUON STILL 캔들 상세페이지 — 작업 계획 (Claude, 라운드 1)

## 목표 (한 줄)
첫 구매 상품 STILL의 오늘의집용 세로형 상세페이지 `canvases/muon/Detail_Still.dc.html`(860폭)을 SLOW SUPPER 상세와 같은 톤으로 만든다.

## 완료 기준
- [x] `generators/muon/build.py`에 `detail_still()` 추가, `__main__`에서 호출 (생성 파일 손수정 없음)
- [x] `canvases/muon/canvas.json`에 보드 추가: x 3000 · y 3250 · 860×3650 (Landing 1000~2920 오른쪽, 겹침 없음)
- [ ] `python3 generators/muon/build.py` → `Detail_Still.dc.html` 생성 (**이번 세션은 Python 실행 권한이 막혀 미실행**)
- [ ] `python3 tools/preview.py` + `node tools/screenshot.js . <out>`: 기존 28장 + 새 1장 board=page 일치. 보드 높이 3650은 **추정값**, 실측 page 높이로 canvas.json `h`를 맞춰야 함
- [x] 제품 정보는 facts.py `still`만: 39,000원 · 소이 왁스 200g · 약 45시간 · 코튼 심지. 향·용기는 `[00]`
- [x] 확정 카피만 사용: Stillness, scented. — 향이 있는 고요함. / Make room for warmth. — 온기가 머물 자리를 만들어요. (+ AFTERGLOW·SLOW SUPPER의 확정 카피)
- [x] 할인 표현·WARM WEEK·크리스마스·얼굴·실존 로고 없음, 가상 브랜드 고지 있음
- [x] `generators/web/muon.py` 건드리지 않음
- [ ] 소유자가 아래 카피 후보 선택 → `[00]` 교체
- [ ] GPT 사진 m24 2장 도착 → 다시 생성하면 그림 대신 사진으로 바뀜

## 페이지 구성 (위→아래)
1. 머리줄 MUON | STILL · N°01
2. CANDLE · 캔들 / **STILL** / Stillness, scented. 향이 있는 고요함. / 39,000원 · 사양 한 줄 / 히어로 사진 `m02_still_candle`
3. /01 FIRST PIECE — 첫 구매 상품 소개 (제목·본문 `[00]`)
4. /02 ONE ROOM — 같은 원룸 BEFORE 켜기 전 / AFTER 켠 뒤 (제목 `[00]`, 사진 대기 중엔 그림)
5. /03 SPEC — 가격 · 왁스·용량 · 연소 시간 · 심지 · 향 `[00]` · 용기 `[00]` + 가상 브랜드 고지
6. /04 WITH — AFTERGLOW(129,000원) · SLOW SUPPER(4P 세트 62,600원), 확정 카피, 정가만(할인 표현 없음)
7. 마무리 Make room for warmth. 온기가 머물 자리를 만들어요.

## 역할
- **Claude**: 기획, 생성기 구현, 보드 배치, 미리보기·스크린샷 점검, 소유자 카피 후보 정리, 통합 PR(`review/all`)
- **GPT**: 원룸 전후 사진 2장 생성 (아래 사양)
- **Gemini**: 새 사진 2장이 기존 m02와 이어지는지 시각 검토

## 라운드 2 정리 (Claude)
- GPT 판단 수용: request.md는 "기존 사진만"이라 m24 신규 제작은 **소유자 허용 전까지 보류**. 아래 사양·`image-prompts.md`는 허용 시에만 사용.
- PR #34 m20 전후는 점등 컷에 협탁 램프가 같이 켜지고 캔들이 식탁 위 → "캔들 하나로 바뀌는 방"과 어긋나 그대로 쓰지 않음. 그동안 /02는 생성기의 그림(대체 SVG) 유지.
- Gemini 승인은 구조·코드 기준. 사진 continuity 검토는 사진 확보 후.
- 여전히 막힘: 이 세션도 Python·셸 실행 권한이 거부돼 `build.py`/`preview.py`/`screenshot.js` 미실행, 보드 높이 3650은 추정값 그대로.
- 소유자 결정 필요: ① 카피 후보(아래) ② 사진: (가) m24 신규 제작 허용 / (나) m20 전후를 램프 포함 그대로 사용 / (다) 그림 유지

## 라운드 3 정리 (Claude)
- GPT `CHANGES`의 실제 내용 = "생성·실측 필요" + "소유자 결정 필요". 코드 수정 요청은 없음. Gemini `APPROVE`도 구조 기준 → 둘 다 수용, 이번 라운드 코드 변경 없음.
- 실행 3회째 막힘: Python·PowerShell·Bash 모두 자동 거부(승인 창 없는 세션). `Detail_Still.dc.html`은 **아직 없음**(Glob 확인).
- 대신 읽어서 점검: `detail_still()`이 부르는 함수(with_photo·flat·candle(label=None)·lamp·plate_top·label·row)와 facts 키(`still.price/spec`, `glowlamp.price`, `supper.set_price`) 모두 있음, `spec.split('·')` 3칸 맞음. 쓰는 사진 m02·m05·m11 있음, m24는 없음 → /02는 그림으로 나옴. 실행하면 오류 없이 돌 것으로 봄(실행 확인은 아님).
- 높이 직접 계산 ≈ 3,450~3,550px. canvas.json `h` 3650은 잘림 없는 쪽이라 **실측 전까지 그대로 둠**.
- 영상 필요 없음 → ffmpeg 안 씀.
- **다음 할 일(실행 가능한 세션 / 소유자)**: `python3 generators/muon/build.py` → `python3 tools/preview.py` → `node tools/screenshot.js . <out>` 29장 board=page 확인 → `h` 실측값으로 맞춤 → `review/all` PR. 소유자: 카피 후보·사진 (가)(나)(다) 선택.

## GPT에게 줄 일 — 사진 2장 (소유자 허용 시에만)
| 파일명 | `assets/muon/m24_still_before.jpg`, `assets/muon/m24_still_after.jpg` |
|---|---|
| 크기·비율 | 1600×2000 JPEG (4:5 세로), 두 장 모두 같음 |
| 장면 | 같은 작은 원룸(침대 끝·낮은 협탁·리넨 커튼·베이지 벽)을 **같은 카메라 위치·화각**으로 두 번 |
| before | 해 진 직후, 천장 형광등만 켠 차갑고 평평한 회색빛. 캔들 없음(또는 꺼진 채로 협탁 위) |
| after | 천장 불 끄고 협탁 위 STILL 캔들 하나만 켬. 따뜻한 호박색 빛이 벽에 번짐. 나머지 물건·배치 동일 |
| 캔들 모양 | `m02_still_candle.jpg`와 같은 브러시드 구리 원통 용기, 흰 소이 왁스, 심지 1개, 라벨·로고 없음 |
| 금지 | 사람·얼굴·손, 실존 브랜드 로고·제품, 글자, 크리스마스 소품(트리·리스·전구줄·눈), 할인 문구, 제3자 사진 합성 |
| 톤 | MUON 기존 사진과 같은 베이지·스톤·구리. 과한 보케·HDR 없이 사진처럼 |
| 확인 | 두 장을 나란히 놓아 가구 위치·창·그림자 방향이 일치, 차이는 조명과 캔들 불뿐 |

PR #34(`ai/issue-33`)의 `m20_studio_*`/`m23_living`이 이 전후 사진으로 쓸 만하면 그걸 같은 파일명으로 가져와도 됨(이번 세션은 그 브랜치를 읽을 권한이 막혀 확인 못 함).

## Gemini에게 줄 일 — 시각 검토
- 대상: `assets/muon/m24_still_before.jpg`, `assets/muon/m24_still_after.jpg`, 비교용 `assets/muon/m02_still_candle.jpg`
- focus: `continuity` — ① 두 장의 방·가구·카메라 위치가 같은가 ② 캔들이 m02와 같은 구리 원통인가 ③ 사람·로고·글자·크리스마스 소품이 없는가 ④ after의 빛이 캔들 하나로 자연스러운가
- 결과는 Actions 산출물로만 보관, #12에 raw `[Gemini]` 댓글 금지

## 소유자에게 고를 카피 후보 (번역 병기, 고르기 전까지 `[00]`)
**/01 제목**
- A. 처음 들이는 온기 하나 — *The first warmth you bring home.*
- B. 방에 하나만 둔다면 — *If you keep just one thing in the room.*
- C. 불 하나로 시작하는 집 — *A home that starts with one flame.*

**/01 본문**
- A. 큰 가구를 바꾸지 않아도 돼요. 저녁에 불 하나를 켜는 것만으로 방의 온도가 달라져요. — *No need to change the furniture. Lighting one flame in the evening changes the temperature of the room.*
- B. MUON을 처음 만나는 분께 STILL을 먼저 권해요. 작고, 오래 타고, 어디에나 어울려요. — *For your first MUON piece, we suggest STILL. Small, long-burning, at home anywhere.*

**/02 제목**
- A. 같은 방, 불 하나 차이 — *Same room, one flame apart.*
- B. 천장 불을 끄고, 캔들 하나 — *Ceiling light off, one candle on.*

**향 이름** (facts.py에 없음 → 정하면 FACTS에도 추가 필요)
- A. 무향 (Unscented) / B. 우디 앰버 (Woody Amber) / C. 리넨 & 시더 (Linen & Cedar)

**용기**: A. 구리 도금 스틸 (Copper-plated steel) / B. 구리 (Copper) — 사진 속 용기 기준, 사실값이라 FACTS 결정 필요
