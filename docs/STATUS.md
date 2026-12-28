# 현황판 (STATUS) — 모든 세션이 가장 먼저 읽는 문서

> 관리 세션(부모): **"GitHub와 GPT 협업 설정"** `session_0113BLebGkv6FdHmQ8rnn7eH`.
> 소유자는 이 세션에만 지시해요. 다른 세션은 소유자에게 직접 묻지 말고, 이 문서와 부모 세션을 통해 주고받아요.
> 마지막 갱신: 2026-12-14 01:25 UTC (관리 세션)

## 1. 읽는 순서 (새 세션·이어받는 세션 공통)
1. 이 문서 `docs/STATUS.md`: 누가 무엇을 하는지, 브랜치 잠금, 우선순위, 남은 일
2. `CLAUDE.md` / `AGENTS.md`: 소유자 규칙
3. `docs/PROJECT_BRIEF.md`: 확정 카피·색·폰트, 버린 안, 맨 아래 소유자 결정 기록
4. `docs/FACTS.md`: 가격·도수·용량·숙박 정보 (자리표시자 `[00]` 규칙보다 우선, 2026-12-10 소유자 결정)
5. `docs/MANIFEST.md`: 28장 납품표 / `docs/video/`: 광고영상

## 2. 공통 정보
| 항목 | 값 |
|---|---|
| 저장소 | `kimminseo04/brand-portfolio` |
| 통합 브랜치 | `review/all` (모든 작업은 여기로 모음. `main` 머지·승인은 소유자 명시 요청 때만) |
| GPT 연락 창구 | PR #12 댓글. 태그 `[Claude]` / `[GPT]`, 태그 없음 = 소유자 |
| 검토용 PR | #13 (`review/all` → `main`, 병합 금지) |
| 커밋 작성자 | `git -c user.name=kimminseo04 -c user.email=kimminseo04@users.noreply.github.com commit` |

## 3. 세션 명부
| 세션 | ID | 맡은 일 | 상태 (12-23) |
|---|---|---|---|
| 관리 (부모) | `session_0113BLebGkv6FdHmQ8rnn7eH` | 우선순위·배분, GPT 창구, 검토·통합, 최종 점검, 이 문서 관리 | 운영 중 |
| 작업 A "Claude↔GPT 자동 협업 이어가기" | `session_0113BLedcufcKRy9VyW4FxxR` | 주 작업자: GPT PR 통합, 웹·배너, 광고영상 렌더 | 광고영상 6편, 작업 B 6건, 소유자 확인 항목 수정 완료(12-14). 대기 |
| 작업 B "28장 디자인 검토 (GPT 인계)" | `session_0113BLedYUWtACXqEq9ysy6X` | 28장 검토 수정 (`claude/photoreal`) | 검토 결과 회신 완료(12-14). 대기. 커밋 c754302는 로컬에만 있고 남은 수정은 작업 A가 옮김 |
| 작업 C (소유자 지시 세션) | `session_0113BLeaDhqLv6JzJy887Lm3` | 포트폴리오 사례 원고 NOCTURNE·RANOK(PR #39), STILL 상세 높이 보정(81343ec), 이슈 #40 생성 | 12-23 보고 완료 |
| Claude Code Project | `chan_012Y5NB43yXrbeHisinvqd9b` | (관리 세션에서 메시지 불가) | 확인만 |
| GPT (ChatGPT·Codex) | - | 사진 생성, 비교안 | PR #12로만 연락 |
| AI팀 (소유자 PC의 Claude·GPT·Gemini, `docs/AI_TEAM.md` on `claude/automation`) | - | `ai-team` 라벨 이슈를 `ai/issue-<번호>` 브랜치에서 처리 → `review/all` PR | 12-14 시작. 소유자 PC가 켜져 있을 때만. 실행 권한(Python·웹 접속)이 막혀 생성·조사는 못 하는 경우 있음 → 관리 세션이 보충 |

## 3-1. 12-23 소유자 7건 (작업 C, review/all 8a37a31에 합침)
- 완료: STILL 29,000원(근거 FACTS), RANOK 네이비 #0E1A26 + 모래 #D8C3A0, 주류 카드 작은 글씨 정리, 주류 랜딩·상세 띠 버건디 #7A1C2E
- 코드만 완료·사진 대기: SLOW SUPPER 흰 무광 그릇 사진 20장(#41, 그 전까지 상세 사진은 옛 연청 그릇), MUON 홈 전후 6장(#42, 오면 자동 전환), STILL 상세 전후 2장(#40)
- 남음: 광고영상 옛 그릇·RANOK 색(사진 뒤 작업 A 판단), claude.ai MUON 캔버스 동기화(작업 A)

## 3-2. 12-23 오후 현황 (소유자: 작업은 12-27 08:00 KST 재개)
- AI팀 사진: #42 홈 전후 6장(PR #43)·#40 STILL 전후 2장(PR #44) 검토 통과, 아직 review/all 아님. #41 그릇 20장은 GPT 사용 한도로 멈춤(ai/issue-41에 계획만)
- 12-27에 작업 C가 #40~#42를 한꺼번에 반영(웹 카드 4 m26 식탁 전후 교체 포함, 소유자 결정). 그때 작업 C 임시 잠금 다시 확인
- 광고영상 6편: #45 시작 프레임 17컷 반영·엔드카드 고지 가림 수정(a0602cd). #45 PR이 열리면 render.py 충돌 가능(같은 기능 1d57981) → 프레임·기록만 받기
- 사진 반영 뒤: MUON 영상 그릇 컷 재렌더, 스토리보드 웹 재생성, claude.ai MUON 캔버스 재동기화(작업 A)

## 3-3. 광고영상 실사화 (12-23 소유자)
- 소유자가 원하는 영상: 실제 촬영처럼 보이는 실사 광고(카메라 움직임만 넣은 사진 영상이 아님). 스토리는 그대로
- **규칙 변경**: 영상에 가상 인물 얼굴 허용(영상 AI가 만든 가상 인물만, 실존 배우·유명인 닮음 금지, 성인만). 주류는 계속 마시는 장면 없음
- 35컷 실사 프롬프트: `docs/video/LIVE_ACTION_PROMPTS.md`. 소유자가 Sora·Veo·Gemini 앱으로 만들어 `exports/video/clips/<컷>.mp4`로 → 관리 세션 검토 → 작업 A 편집

## 4. 브랜치 잠금 (겹치는 수정 방지)
한 경로는 한 세션만 고쳐요. 다른 세션 영역을 고쳐야 하면 먼저 부모 세션에 알리고, 부모가 이 표를 바꾼 뒤 시작해요.

| 경로 | 담당 |
|---|---|
| `generators/video/`, `tools/video_*`, `exports/video/`, `docs/video/` | 작업 A |
| `generators/web/`, `generators/promo/`, `web/`, `exports/banners_web/`, `exports/cards_web/` | 작업 A |
| `generators/{nocturne,muon,ranok,common}/`, `canvases/`, `preview/`, `exports/B/`, `docs/MANIFEST.md` | 작업 A (작업 B는 `claude/photoreal`에서만, 통합은 부모 승인 뒤) |
| `portfolio/`, `tools/portfolio.py`, `tools/portfolio_capture.js`, `docs/portfolio/*_case.md` | 작업 C |
| **임시 (12-28, AI팀 사진 #40·#41·#42 반영이 끝날 때까지)**: `generators/{muon,nocturne,ranok,common}/`·`promo`·`web`·`canvases/`·`preview/`·`exports/*_web`·`exports/B`·`assets/muon/`·`portfolio/` (영상 경로 제외) | **작업 C** (`claude/adoring-shannon-f8mjlj`, 소유자 지시 "사진 다 나오면 바로 반영"). 작업 A는 영상만 |
| `docs/STATUS.md`, `CLAUDE.md`, `AGENTS.md`, `docs/COLLABORATION.md` | 관리 세션 (다른 세션은 3·6절 자기 줄만 고침) |
| `gpt/*` 브랜치 | GPT. Claude는 읽고 통합만 |
| `ai/issue-*` 브랜치, `.ai-team/` | AI팀. 30초 영상 파일(`docs/video/*_30s*`, `tools/video/assemble-30s.ps1`, `exports/video/*30s*`)도 AI팀 몫이라 작업 A는 이 이름의 파일을 만들지 않음 |
| `.github/` (Gemini 검토 워크플로·요청 파일) | 소유자·GPT(12-14 추가). 요청 파일 갱신은 관리 세션만, CLAUDE.md 'Gemini visual review handoff' 절차대로 |

규칙: 푸시 전 `git fetch && git rebase origin/review/all`. 강제 푸시 금지. 생성물은 생성기를 고친 뒤 다시 만들기.

## 5. 우선순위
1. ~~광고영상 렌더~~ 완료 → 작업 B 미반영 6건 통합 (작업 A)
2. GPT "작업 완료" 신호 확인 뒤 소유자 결정 자료 정리 (관리)
3. 작업 B의 미푸시 검토 수정을 `review/all`과 대조해 필요한 것만 통합 (관리 → 작업 A/B)
4. 최종 점검: 28장 크기, 음주 고지 13장, 390px 가로 스크롤, 납품표 (관리)

## 6. 남은 일 · 소유자 결정 대기
- [x] 소유자 결정 (12-10에 이미 결정·반영, 12-14 기록 확인): 서체 결정 C(249be62), RED NOEL 라벨 히비스커스·크랜베리(5e1775e), 사이트 소개 문구 승인안(5df2b52), SNOW RIOT 흰 병(5e1775e), 레이아웃은 Claude 생성기 + GPT 사진 통합안으로 진행
- [x] 12-14 수정 8건(09b0bec) 소유자 검토: 1·5·6·7·8 유지, 2 NOCTURNE 상세 히어로 페이드 되돌림, 3 MUON 랜딩 라벨 번역 유지+한 줄 고정, 4 MUON 번역 존댓말 '온기가 머물 자리를 만들어요.' — 이후 소유자 요청으로 전체(메인·배너·카드·랜딩·웹·사이트·광고영상 엔드카드·브리프) 통일
- [ ] Gemini 검토(12-14 추가): 워크플로는 작동하나 실제 검토 실행이 `GEMINI_API_KEY is not configured`로 실패(run 49191327146). 소유자가 GitHub 저장소 Settings → Secrets and variables → Actions에 결제 꺼진 Google AI Studio 키를 넣어야 함
- [x] GPT 자동 호출 (`tools/relay/gpt-relay.ps1`): 12-14 소유자 PC에서 연결 시험 성공. PR #12 시험 댓글에 Claude·[GPT] 둘 다 응답(03:53, 03:55). 릴레이 수정은 PR #14(2fd1ca0, bef56f6: Claude 댓글은 [Claude] 태그 필수). 릴레이는 소유자 PC가 켜져 있을 때만 작동
- [x] 광고영상 최종본 `exports/video/final/` (작업 A, 12-14): 60초 16:9 ×3 + 15초 9:16 ×3. Flow 크레딧 소진으로 17컷은 사진 기반 임시 컷, 크레딧이 생기면 `docs/video/FLOW_17.txt`로 교체. 음악은 Flow Music 생성 대기(없이 환경음만)
- [x] 작업 B 대기 질문: 회신함. 푸시·PR #13 댓글은 하지 않음
- [x] 작업 B 검토 수정 중 미반영 6건 → 작업 A가 옮김 (af8be3a) (NOCTURNE 랜딩 라인업 크롭·390px 라인업, 상세 고지문 줄바꿈, RANOK 지도 라벨·640px 화살표, export_b.js 경로)
- [x] 소유자 확인 항목 중 카피 변경 없는 것 (작업 A, 12-14): 번역 보완 5곳, MANIFESTO 연기 얼룩·'연주' 서체, NOCTURNE 상세 히어로 경계선, RANOK 상세 히어로 크롭, RANOK 카드 3 대비, MUON SLOW SUPPER '환대' 겹침
  - 확인 결과 이미 해결돼 있던 것: RANOK 카드 1 "FIVE WAYS · 다섯 가지", STACVORE 영어·한국어 길이(카드 3·랜딩 모두 전체 문장 병기), NOCTURNE 상세 라벨 빈 병(현재 n08 컷은 라벨 있음)

- [ ] AI팀 30초 홍보 영상 (12-14 12:00 UTC 기준)
  - #28 RANOK → PR #29 (헤드 8f14aa4): 관리 세션 검토 통과, 제목 깨짐 고침, [Claude] 댓글. 병합은 소유자 결정. 최종본은 소유자가 Veo 클립을 넣은 뒤 만듦
  - #27 MUON: 12-15 재실행. 산출물은 ai/issue-27(bf5fad7)에 다 있음(임시판 30초·1920×1080·30fps·H.264, 카피 확정본 일치) but GPT 사용 한도로 마무리 전 멈춤, PR 아직 없음. 주의: `tools/video/assemble-30s.ps1`을 #28과 따로 새로 만들어 두 PR을 함께 병합하면 이 파일이 충돌(add/add) → 병합 시 하나로 통일 필요
  - #26 NOCTURNE: 아직 시작 안 됨

- [x] 12-21~23 MUON 마케팅 사례 (#34·#35·#37 모두 review/all 병합, 12-23)
  - #33 생활 사진 7장 → PR #34: 통과, 소유자 승인으로 review/all 병합(f5917cd). 인스타 카드뉴스(작업 A)도 병합(a40d2ce)
  - #32 마케팅 사례 원고 → PR #35: 통과. 소유자 결정 5건 반영(56392c5): 제안 전부 확정, 인스타그램 발견 채널, 자사몰 재구매 혜택 = 할인 없이 함께 쓸 조명·그릇 소개, KPI `[00]` 유지, STILL 상세 제작
  - #36 STILL 상세 → PR #37: 구조 통과. 생성 파일·높이 3515는 관리 세션(6c486d2)·작업 C(81343ec)가 보충. 29장 board=page. 카피·향·용기는 소유자가 12-23 작업 C 세션에서 결정(/01 처음 들이는 온기 하나, /02 같은 방, 불 하나 차이, 향 우디 앰버, 용기 구리 도금 스틸) → PR #39 브랜치에 반영
  - #38 비슷한 브랜드 문구 조사 → STILL 카피: AI팀 결론 T2+B1+A1(Evening begins when you light the candle. / 집에 들어와 가방을 내려놓아요… / Same room, softer.). 소유자 PC에서 웹 접속이 막혀 브랜드 조사표는 비어 있음. 소유자 선택 대기
  - #40 STILL 원룸 전후 사진 m24 2장 (작업 C가 생성, AI팀 대기)
  - 소유자 방향(12-21): 퇴근 후 아무도 없는 어두운 집의 감정을 빛의 온기로. 단, 그 감정을 직접 말하지 않음(거부감)
  - MUON 생성 순서: `generators/muon/build.py` → `generators/promo/pages.py` (상세·랜딩 홍보 섹션). build.py만 돌리면 Detail_SlowSupper·Landing이 짧아짐
- [x] PR #39 (작업 C, 소유자 지시 "최종본만"): NOCTURNE·RANOK 사례 원고 + #34·#35·#37 병합 + STILL 카피 확정 + 새 `portfolio/`(index.html·portfolio.pdf 27쪽, tools/portfolio.py·portfolio_capture.js). 관리 세션 검토 통과, 모바일 메뉴·markdown 안내 손질(1d42f66) 후 소유자 승인으로 review/all 병합(d8e0605, 12-23). #35·#37도 함께 병합 처리됨
- [x] 12-23 소유자 위임: 세 사례 목표 수치(근거·출처 포함)·RANOK 기준 인원 초과 1인 1박 30,000원(근거 의귀소담) → 작업 C 7acf04b·92e065f·c3d2043, 관리 세션 검토 후 review/all 반영. 포트폴리오 PDF 28쪽. 남은 자리표시: `[KAKAO CHANNEL URL]`, 포트폴리오 `[이름]`·`[연락처]`
- [x] web/cards/muon.html 소개 문구 → 5장 세트 설명으로 정정(작업 A, 73dfc2f)

## 7. 보고 방식 (하위 세션)
- 일 하나가 끝나면: 커밋·푸시 → 이 문서 3절 자기 상태와 6절 체크를 한 줄 갱신 → 부모 세션에 send_message로 한 줄 보고 (`[완료] 무엇 / 커밋 / 다음`).
- 막히면: `[막힘] 무엇 / 필요한 것`. 소유자 결정이 필요하면 후보와 번역을 정리해 부모에 보내기 (소유자에게 직접 묻지 않기).
- `docs/COLLABORATION.md` 작업 로그에도 한 줄.

## 8. 대화 한도로 새 세션을 만들 때
부모 세션이 `create_session`으로 만들고 아래를 첫 메시지로 넣어요. 소유자가 직접 할 일은 없어요.
> brand-portfolio(`kimminseo04/brand-portfolio`)의 `review/all`을 받아 `docs/STATUS.md`를 읽고, 3절에서 이어받을 세션 줄(이전 세션 ID)을 자기 ID로 바꾼 뒤 6절의 남은 일을 이어서 해줘. 보고는 7절 방식으로 관리 세션 `session_0113BLebGkv6FdHmQ8rnn7eH`에.
