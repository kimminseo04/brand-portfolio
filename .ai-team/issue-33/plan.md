# 이슈 #33 작업 계획 — MUON 생활 장면 사진 7장 (2026-12-21, Claude 작성)

## 1. 최종 결과물 (소유자가 받는 것)
- `assets/muon/` 사진 7장 (4:5, 1080×1350): m20_studio_after / m20_studio_before / m21_supper_after / m21_supper_before / m22_entry_after / m22_entry_before / m23_living
- MUON 홈페이지 `web/muon/index.html`: 인트로 바로 다음 "전후 비교" 끌어서 보는 슬라이더 3개(A 원룸 · B 한 끼 · C 현관) + 컬렉션 카드에 마우스를 올리면 생활 장면으로 바뀜
- 인스타그램 카드뉴스(4:5) 4장 구성안 + 카피 후보(번역 포함) → 소유자가 고른 뒤 제작

## 2. 진행 순서
1. Claude: 홈페이지 슬라이더 자리 먼저 만듦(사진 없으면 "사진 준비 중 · 파일명" 줄무늬 자리표시자) — **완료(코드)**
2. GPT: 사진 7장 생성 → 지정 파일명으로 저장
3. Claude: 사진 7장 + 참고 제품 3장을 한 장으로 모은 대조표 PNG(`.ai-team/issue-33/contact-sheet.png`) 제작 → Gemini에게 전달
4. Gemini: 아래 기준으로 장별 통과/불통과 판정
5. 불통과 → GPT 재생성(같은 문제 2회 넘게 반복되면 멈추고 "소유자 확인 필요")
6. Claude: `python3 generators/web/build.py` 실행(사진이 있으면 자리표시자가 자동으로 사진으로 바뀜), 화면 확인
7. 소유자 카드 카피 선택 → Claude 카드뉴스 제작 → `node tools/export_web_cards.js`

## 3. 분담
| 누가 | 할 일 |
|---|---|
| Claude | 홈페이지 슬라이더·생활 장면(`generators/web/muon.py`), 대조표 PNG, 카드뉴스 구성·카피 후보, 빌드·검수 |
| GPT | 사진 7장 생성·저장. 생성 불가 시 `image-prompts.md`에 남기고 "소유자 확인 필요" |
| Gemini | 대조표를 보고 장별 통과/불통과 판정(수정 지시 아님, 관찰만) |

## 4. GPT에게 줄 일
- 프롬프트 원문: `docs/briefs/gpt-muon-lifestyle.md`의 블록을 **그대로** 붙여넣기. 대화에 먼저 첨부: `assets/muon/m05_afterglow_lamp.jpg`, `m02_still_candle.jpg`, `m08_set_group.jpg`
- 요약(원문이 우선):
  - 구도: 풀프레임 24–35mm, 앉은 눈높이, f/2.8–4. 실제 집 사진처럼(노이즈·약한 비네팅), 스튜디오·3D 렌더 느낌 금지
  - 공간: 한국 20대 후반~30대 1인 원룸 6~8평, 흰 벽지, 밝은 원목 바닥, 싱글 침대, 작은 책상, 창 하나, 약간의 생활감
  - 조명: "후" 2700K 따뜻한 조명·캔들만, 깊은 그림자 / "전" 6500K 천장 형광등, 그림자 없는 평평한 빛
  - 색·소재: AFTERGLOW(둥근 백토 도자 받침 + 리넨 원통 갓), STILL(구리 원통 캔들), SLOW SUPPER(연청·아이보리 스톤웨어) — 모양·색 변경 금지
  - 금지: 사람 얼굴(손·뒷모습만), 실존 로고·글자, 크리스마스 장식, 과포화, 과한 소품, 완벽한 대칭, 떠 있는 물건
  - 전/후: "후"를 먼저 만들고 그 사진을 **편집**해 "전"을 만듦(구도·가구 위치 동일)
- 파일명·위치: `assets/muon/` 에 m20_studio_after.jpg, m20_studio_before.jpg, m21_supper_after.jpg, m21_supper_before.jpg, m22_entry_after.jpg, m22_entry_before.jpg, m23_living.jpg (4:5, 1080×1350, JPG)

## 5. Gemini에게 줄 일
- 입력: Claude가 만든 `.ai-team/issue-33/contact-sheet.png` (사진 7장 + 제품 참고 3장, 각 칸에 파일명)
- 장별 판정 기준 (하나라도 어기면 불통과):
  1. 20대~30대 1인 원룸으로 보임(넓은 집·고급 인테리어 아님). m23만 1.5룸 허용
  2. 사람 얼굴 없음(손·뒷모습 일부만)
  3. 조명·캔들·그릇 모양과 색이 참고 3장과 같음
  4. 전/후 짝(m20·m21·m22)의 구도·가구·창 위치가 같고 빛만 다름
  5. 실존 브랜드 로고·글자 없음, 크리스마스 장식 없음
  6. 실제 사진처럼 보임(3D·광고 스튜디오 느낌 아님), 떠 있는 물건·손가락 기형 없음
- 출력: 파일명별 `통과/불통과 + 이유 한 줄`. 결과는 관찰로만 다룸

## 6. 카드뉴스(4:5) 구성안 — 카피는 후보, 소유자 선택
1. 원룸, 조명 하나로(m20 전후) · 2. 한 끼 전후(m21) · 3. 제품 3가지(가격은 `generators/common/facts.py`) · 4. 구매 안내 + "Make room for warmth. / 온기가 머물 자리를 만들어요."(확정)
- 1장 후보: ① Same room. One light. — 같은 방, 조명 하나. ② Switch off the ceiling. Switch on the evening. — 천장 등을 끄고, 저녁을 켜요. ③ (확정 카피 재사용) Just enough light to change everything. — 모든 걸 바꾸기에 딱 충분한 빛.
- 2장 후보: ① Not just a meal. A welcome. — 때우는 끼니 말고, 대접받는 저녁. ② A table for one, set properly. — 혼자여도 제대로 차린 식탁. ③ (확정 카피 재사용) Every meal is a warm welcome. Nothing more. — 모든 식사는 따뜻한 환대예요. 그 이상은 필요 없어요.

## 7. 사진이 아직 없는 자리 (GPT 작업 후 자동 반영)
- `generators/web/muon.py` `SCENES`: m20/m21/m22 `_after`·`_before` → 홈페이지 `#light` 슬라이더 6칸 (없으면 자리표시자)
- `LINE_SCENE`: STILL 카드 → m23_living, SLOW SUPPER 카드 → m21_supper_after, AFTERGLOW 카드 → m20_studio_after (없으면 겹침 없이 기존 제품 사진만)
- 사진을 넣은 뒤 `python3 generators/web/build.py` 다시 실행해야 `web/`에 반영됨

## 8. 소유자 확인 필요
- 카드 1·2장 카피 선택(6절)
- 홈페이지 슬라이더 섹션 제목에 확정 카피 "Just enough light to change everything."을 인트로와 한 번 더 썼음 — 괜찮은지
- `generators/web/`는 STATUS 4절에서 작업 A 잠금 경로 — 이슈 요청대로 AI팀이 고쳤으니 통합 시 관리 세션에 알릴 것
