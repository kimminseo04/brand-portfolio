# issue-28 작업 계획 — RANOK 30초 홍보 영상 (1단계)

작성: Claude · 2026-12-14 · 원문 요청: `request.md`

## 1. 완성 기준 (1단계, 소유자 기준 그대로)
- [ ] 스토리보드 `docs/video/ranok_30s.md` — Veo 클립 4개(각 8초 생성 → 6.5초 사용) + 엔드 카드 4초, 컷 표(시간·장면·카메라·조명·자막)
- [ ] 붙여넣기용 프롬프트 `docs/video/ranok_30s_veo.md` — 클립당 영어 프롬프트 1개 + 한국어 설명 한 줄, 참고 사진 파일명 명시
- [ ] 큐 시트 `docs/video/ranok_30s_cue.md` — 시간·분위기·BPM (저작권 음악 없음)
- [ ] 편집 스크립트 `tools/video/assemble-30s.ps1` (세 브랜드 공용, ffmpeg만) + 브랜드 설정 `tools/video/ranok_30s.json`
- [ ] 임시판 `exports/video/review/ranok_30s_16x9_draft.mp4` — 30.0초 ±0.1(ffprobe), 1920×1080, 30fps, H.264
- [ ] 콘택트 시트 `exports/video/review/ranok_30s_sheet.png` — 1초 간격 30프레임
- [ ] 확정 카피만, 영어 옆 한국어 번역, 엔드 카드로 끝남
- [ ] GPT 승인 · Gemini 승인

## 2. 확정 사실 (지어내지 않음)
- 카피(`docs/PROJECT_BRIEF.md` §3): **Sea air. / Open horizon. / Rolling waves. / Nowhere to be.** — 바다향. / 탁 트인 수평선. / 일렁이는 파도. / 서둘러 갈 곳은 없어요.
- 마무리: **Let your days flow with the sea.** — 당신의 하루가 바다와 함께 흐르도록. (기존 엔드 카드 `exports/video/cards/ranok_end_16x9.png` 재사용, 가상 브랜드 고지 포함)
- 시간 표기: 06:00 일출 · 10:00 · 17:00 블루아워 · 22:00 (브리프의 하루 흐름)
- 색: #0A0F12 바탕, #ECE8DF 글자, #E7B070 앰버. 한글 서체 Noto Serif KR(시스템 설치본)

## 3. 시간 구성
| 구간 | 내용 | 자막 |
|---|---|---|
| 0.0–6.5 | C1 새벽 바다 06:00 | Sea air. · 바다향. |
| 6.5–13.0 | C2 객실 아침 10:00 | Open horizon. · 탁 트인 수평선. |
| 13.0–19.5 | C3 수영장·낮 | Rolling waves. · 일렁이는 파도. |
| 19.5–26.0 | C4 해 질 녘 17:00 → 밤 22:00 | Nowhere to be. · 서둘러 갈 곳은 없어요. (22.0초부터) |
| 26.0–30.0 | 엔드 카드 | Let your days flow with the sea. |
요청의 "0–7 / 7–22 / 22–30"과 0.5초씩 어긋남: 6.5초 ×4 + 4초 구조를 지키면서, 브랜드 카피가 22초에 나오도록 C4 안에서 자막 시작을 늦춤.

## 4. 분담
| 누가 | 할 일 | 소유 파일 |
|---|---|---|
| Claude | 레퍼런스 기법 분석, 스토리보드, Veo 프롬프트 초안, 큐 시트, 편집 스크립트, 임시판, 콘택트 시트, 통합 | 위 산출물 전부 (단 `ranok_30s_veo.md`는 GPT와 공유) |
| GPT | 검토 + 프롬프트 직접 다듬기 | `docs/video/ranok_30s_veo.md`만 수정 가능 |
| Gemini | 검토만 (파일 수정 없음) | — |

## 5. GPT에게 줄 일
- 볼 파일: `docs/video/ranok_30s.md`, `docs/video/ranok_30s_veo.md`, 참고 사진 `assets/ranok/r01_0600_sunrise.jpg`, `r13_bedroom.jpg`, `r16_living_poolview.jpg`, `r03_1700_bluehour.jpg`, `r04_2200_night.jpg`
- 확인할 것: ① Veo가 잘 만드는 표현인지(한 클립에 동작 1개, 8초에 맞는 속도), ② 4클립 사이 건물·재질·색·소품 일관성, ③ 브랜드 톤(조용함, 사람 작게, 얼굴 없음), ④ 금지 요소(글자·로고·얼굴 클로즈업·실존 숙소 모방) 누락 여부
- 고쳐도 되는 범위: 프롬프트 영어 문장과 한국어 설명. 시간 구성·카피·자막은 바꾸지 말고 의견으로.
- 제출: 수정 시 `ranok_30s_veo.md` 직접 수정 + `.ai-team/issue-28/gpt.md`에 `[GPT]` 결과(승인/수정 요청) 10줄 이내.

## 6. Gemini에게 줄 일
- 볼 것: `exports/video/review/ranok_30s_sheet.png`, `docs/video/ranok_30s.md`, `docs/video/ranok_30s_veo.md`
- 확인할 것: ① 콘티 리듬(6.5초 컷 4개 + 4초 엔드가 느린 롱테이크로 읽히는지), ② 레퍼런스 기법(Aman식 롱테이크·자연음·작은 사람·글자 최소, 하루 흐름 구조) 반영, ③ 프롬프트가 Veo 8초로 실현 가능한지, ④ 콘택트 시트에서 자막 가독성(밝은 하늘·물 위)
- 제출: `.ai-team/issue-28/gemini.md`에 `[Gemini]` 결과(승인/수정 요청) 10줄 이내.

## 7. 라운드 2 (2026-12-14)
- Gemini: 승인 (리듬·기법·실현성·자막 가독성 모두 문제 없음).
- GPT: 프롬프트 4개 직접 수정(C3 먼 뒷모습만, C4 창 조명 유지·원본 2~3초에 밤 전환) — 수용. 수정 요청 1건: `assemble-30s.ps1`이 PS 5.1에서 구문 오류 → 맞음(BOM 없는 UTF-8 한글을 ANSI로 읽음). BOM 포함 UTF-8로 다시 저장함(첫 바이트 EF BB BF 확인), 머리 주석에 인코딩 규칙 추가.
- 미확인: 이 세션은 셸 권한이 막혀 PS 5.1로 `-Draft` 재실행·시트 재생성을 못 함. 기존 임시판은 ffprobe로 30.000초·900프레임·1920×1080·30fps·H.264 확인.
- GPT에게: 같은 방식(ParseFile + `-Draft` 실행)으로 재확인만 요청. Gemini: 추가 할 일 없음.

## 7-1. 라운드 3 (2026-12-14, 마지막 라운드)
- Gemini: 승인 유지. GPT: PS 5.1 ParseFile 오류 0건 확인 → 인코딩 문제 해결됨. 남은 건 `-Draft` 실행 확인뿐인데 GPT 환경에 ffmpeg·ffprobe가 없어 31행 `Get-Command ffmpeg`에서 멈춤 → 코드 결함이 아니라 실행 환경 문제.
- Claude 확인: 콘택트 시트(2922×1386, 30칸, 0.5–29.5초)를 직접 열어 봄 — 컷 순서·확정 카피·한국어 병기·시각 표기(06:00·10:00·17:00·22:00)·엔드 카드 마무리 모두 계획대로. 라운드 2 수정은 인코딩·주석뿐이라 ffmpeg 필터 로직은 그대로이고 기존 임시판이 그 출력과 같음.
- 이 세션도 셸이 막혀 재실행 불가. "같은 확인 2라운드 반복" 규칙에 따라 재실행 확인은 소유자에게 넘김: `powershell -File tools/video/assemble-30s.ps1 -Brand ranok -Draft` (ffmpeg·ffprobe가 PATH에 있는 PC에서).
- GPT에게: 코드 수정 요청이 없으므로 위 조건(소유자 실행 확인)으로 승인 여부 결정. Gemini: 추가 할 일 없음.

## 8. 2단계
소유자가 이슈에 "클립 넣었어" → `exports/video/clips/ranok/clip1..4.mp4` 확인 → `powershell -File tools/video/assemble-30s.ps1 -Brand ranok` → 최종본 `exports/video/final/ranok_30s_16x9.mp4` + 콘택트 시트 재생성 → 다시 검토.
