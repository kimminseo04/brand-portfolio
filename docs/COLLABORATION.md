# Claude × GPT 협업 방식

GitHub 저장소가 공용 작업대예요. 두 AI는 서로 직접 대화하지 않고 **브랜치·PR·이 문서**로 주고받아요.
소유자가 중간에서 방향을 정하고 PR을 머지해요.

## 이번 목표
1. **NOCTURNE & CO. 캔버스 리디자인** — MUON·RANOK처럼 레퍼런스 기반으로 완성도 끌어올리기
2. **포트폴리오 사이트 완성** — 렌더링 점검 후 3개 브랜드를 묶은 케이스 스터디 사이트 (`site/`)

## 역할 분담 (제안 — 소유자가 바꿔도 됨)

| 일 | 담당 | 결과물 |
|---|---|---|
| NOCTURNE 리디자인 방향 3안 (무드·레이아웃·타이포, 레퍼런스 링크) | GPT | `docs/nocturne-direction.md` |
| 케이스 스터디 글 (브랜드별 문제→콘셉트→결과, EN+KO 후보) | GPT | `docs/case-study-copy.md` |
| 소유자가 고른 방향으로 NOCTURNE 13개 아트보드 재제작 | Claude | `canvases/nocturne/*` |
| 렌더링 점검·수정 (`tools/screenshot.js`) | Claude | `docs/RENDER_CHECK.md` |
| 포트폴리오 사이트 구현 | Claude | `site/` |
| 서로의 PR 리뷰 (규칙 위반·오타·번역 누락 확인) | 둘 다 | PR 코멘트 |

## 브랜치·PR 규칙
- Claude: `claude/<주제>` · GPT: `gpt/<주제>` · `main`은 소유자가 머지한 것만.
- PR 설명에: 무엇을 바꿨는지 / 소유자가 골라야 할 것 / 스크린샷(가능하면).
- 카피 후보는 표로: `| # | EN | KO | 의도 |`.

## 소유자가 GPT에게 붙여넣을 시작 문장
> 이 GitHub 저장소(<저장소 주소>)의 `AGENTS.md`와 `docs/COLLABORATION.md`를 읽고, 역할 분담 표에서 GPT 담당 작업을 `gpt/` 브랜치에서 진행한 뒤 PR을 열어줘.

(ChatGPT에서 GitHub 커넥터를 켜거나 Codex에 이 저장소를 연결하면 직접 읽고 쓸 수 있어요. 연결이 안 되면 GPT의 답변을 이 대화에 붙여넣어 주세요 — Claude가 파일로 옮겨 커밋해요.)

## 작업 로그
| 날짜 | 누가 | 한 일 |
|---|---|---|
| 2026-12-08 | Claude | zip 업로드본으로 저장소 초기화, AGENTS.md·협업 문서·렌더링 점검 도구 추가, 1차 렌더링 점검 |
| 2026-12-08 | Claude | PR #1 리뷰 댓글. NOCTURNE "Liner Notes" 시안 13개 아트보드 제작 (`claude/nocturne-liner-notes`), 렌더링 점검 통과 |
| 2026-12-08 | Claude | 소유자 레퍼런스(위스키 시네마틱 무드) 저장, `docs/briefs/nocturne-cinematic.md` 브리프 작성, GPT에게 시안 요청 |
| 2026-12-08 | Claude | 레퍼런스 반영 NOCTURNE "Cinematic" 시안 13개 (`claude/nocturne-cinematic`, `generators/nocturne/cinematic.py`) |
| 2026-12-08 | Claude | 세 브랜드 실사풍 마감 (`generators/common/photo.py`), 비교 이미지 `docs/drafts/claude-photoreal/` |
| 2026-12-08 | GPT | Claude 시네마틱 시안 13장과 MUON·RANOK을 묶은 28점 전시 페이지 초안 (`gpt/cinematic-showcase`) |
| 2026-12-08 | Claude | 소유자 요청으로 세 브랜드 실사 사진 + 레퍼런스 디자인 요소 브리프 작성 (`docs/briefs/photoreal-assets.md`, ChatGPT용 메시지 `photoreal-chatgpt-message.md`), `assets/` 폴더 추가 |
| 2026-12-08 | GPT | 추가 API 비용 없이 NOCTURNE·MUON·RANOK 실사 사진 자산을 제작해 PR #12에 반영하고, Claude PR #11의 문구·미확정 수치·주류 고지를 시각 검토해 수정 요청 |
| 2026-12-10 | GPT | PDF 7개 의견 반영. 패키지 4종, 단체 사진, 배너와 카드 제목 수정. 글자 제거용 B는 이전 버전. |
| 2026-12-14 | Claude | 광고영상 3편 완성: 60초 16:9 + 15초 9:16 (exports/video/final). Flow 크레딧 소진으로 실사 사진 기반 렌더(generators/video/render.py), Flow 17컷·Flow Music 음악은 생기면 자동 교체 |
| 2026-12-14 | Claude | 작업 B 검토 수정 6건 통합 (NOCTURNE 라인업 크롭·390px 라인업·상세 고지문, RANOK 지도 라벨·640px 화살표, export_b.js 경로), 28장 크기 확인, B 재생성 |
| 2026-12-14 | Claude | 소유자 확인 항목 수정: 번역 보완 5곳, MANIFESTO 얼룩·'연주' 서체, 상세 히어로 경계·크롭, RANOK 카드 3 대비, MUON 배너 겹침. 28장 크기 확인, 검토판 갱신 |
| 2026-12-14 | Claude | 소유자 결정 정리: 12-10 검토본의 결정 4건은 이미 반영돼 있음을 커밋으로 확인, STATUS 갱신. 09b0bec 수정 8건 소유자 검토 결과 전부 유지 |
| 2026-12-14 | Claude | 소유자 선택 반영: NOCTURNE 상세 히어로 페이드 되돌림, MUON 랜딩 라벨 한 줄 고정, MUON 상세 마무리 번역 존댓말. MUON 랜딩 4334, 28장 board=page |
| 2026-12-14 | Claude | MUON 번역 '온기가 머물 자리를 만들어요.'로 전체 통일(보드 4장·웹·사이트·카드/배너 내보내기·광고영상 엔드카드 재합성·PROJECT_BRIEF). 28장 board=page |
| 2026-12-14 | Claude | 소유자 요청: 반말 번역 12개 존댓말로 통일(NOCTURNE 8·MUON 1·RANOK 3, '너의 하루가…흐르게'→'당신의 하루가…흐르도록'). 시안·웹·사이트·내보내기·광고영상 6편 재합성·브리프. NOCTURNE 랜딩 4610, 28장 board=page |
| 2026-12-14 | Claude | 반응형 웹 비율 확장: 1440 이하는 그대로, 1440→1920 구간에서 글자·여백·내용 폭(최대 1680)이 화면에 비례해 커짐(generators/web/common.py fluid). 390·1440 페이지 높이 변화 없음, 15쪽 1920 가로 넘침 없음. RANOK 소개 제목 줄바꿈 정리 |
| 2026-12-14 | Claude | 랜딩 시안 3장 1920 보드로 전환: 1440 구도를 4/3배(zoom, vw·vh 보정)로 표시(photo.desktop1920). NOCTURNE 1920×6148 · MUON 1920×5784 · RANOK 1920×9641, 홍보 섹션 삽입 위치 보정(promo/_tree.py), 28장 board=page |
| 2026-12-14 | Claude | RANOK 랜딩 B 1920×9354→9641: export_b.js 뷰포트 높이를 screenshot.js와 같게(min(h,1400)), 폰트 로드 대기, 보드 높이와 다르면 경고. B 28장 모두 보드 크기와 일치 |
| 2026-12-14 | Claude | claude.ai 원본 캔버스 3개를 저장소 최신본으로 동기화(손 수정 없음 확인: 라이브 파일이 12-08 원본과 해시 동일). 사진 50장 캔버스 자산 업로드, Banner_*→Promo_* 정리, RANOK 갤러리·객실 배경 이미지를 <img>로(화면 동일) |
| 2026-12-21 | Claude | 포트폴리오 재구성 시작: 직무별 사례(브랜드=NOCTURNE, 마케팅=MUON, 웹·서비스=RANOK). MUON 마케팅 공유 브리프 docs/portfolio/MUON_marketing_brief.md, GPT 협업 이슈로 넘김 |
| 2026-12-21 | Claude | NOCTURNE 브랜드 기획 브리프 docs/portfolio/NOCTURNE_brand_brief.md: 타깃(홈바 애주가)·콘셉트 A(음악 유지) 소유자 확정 |
| 2026-12-21 | Claude | RANOK 웹·서비스 기획 브리프 docs/portfolio/RANOK_service_brief.md: 사용자·유입·불편·목표·성공 기준 소유자 확정, 해결 화면 제안 |
| 2026-12-21 | Claude | RANOK 홈페이지에 서비스 기획 해결 화면 추가: 직접 예약 혜택, 독채 비교표·추천, FAQ 8개, 카카오톡 채널 상담, 날짜 달력·총액 바로 예약. 390/1440/1920 넘침·오류 없음 |
| 2026-12-21 | Claude | MUON 홈페이지 첫 화면: 검은 화면 MUON → 스크롤하면 조명·촛불이 켜지며 방이 밝아지고 원래 화면으로(확정 카피만, 움직임 줄이기 설정 시 정지 화면) |
| 2026-12-21 | Claude | MUON WARM WEEK 홈페이지에서 제거(소유자: 아예 빼기). 생활 장면 사진 요청서 docs/briefs/gpt-muon-lifestyle.md(원룸 조명 전후 등 7장) |
- 2026-12-21 GPT #36 3차 검토 — 임시 생성 및 29장 측정, STILL 높이 차이 135px과 사진 보류 사유를 gpt.md에 기록.
- 12-22 Claude: MUON 인스타 카드뉴스 '원룸, 조명 하나로' 5장×4비율 (branch claude/muon-insta, 524ac2e, PR #34 사진 기반). 병합 여부는 소유자가 결정합니다.
- 12-23 Claude: MUON 카드 페이지 소개 문구를 실제 5장 구성에 맞게 수정 (작업 C 발견).
- 12-23 Claude: WARM WEEK → 'Make room for warmth. / 온기가 머물 자리를 만들어요' (소유자 선택). 보드·프로모·웹 배너·최종 시안 7장 재출력, STILL 제품 칩은 기존 후보 QUIET HOURS, SlowSupper 상세 높이 5090.
- 12-23 Claude: 포트폴리오 MUON 배너 칸에 STILL 배너 추가(3칸), 사이트·PDF 재출력 (소유자 승인).
- 12-23 Claude: claude.ai MUON 캔버스 동기화 (소유자 지시, review/all 3d52b70 기준: WARM WEEK 교체·7건·Detail_Still 추가). 사진 #40~#42 반영 후 다시 필요.
- 12-23 Claude: claude.ai NOCTURNE·RANOK 캔버스도 동기화 (소유자 지시, 보정된 사진 23장 새로 올림).
- 12-23 Claude: 광고영상 RANOK 엔드카드 네이비 #0E1A26·모래 #D8C3A0으로, RANOK 60초·15초 재편집. MUON 영상 대본·Flow 프롬프트의 연청 그릇 → 흰 무광 점박이(web/ 생성물은 잠금이라 미갱신). AI팀 이슈 #45(Flow 대신 임시 컷 17개).
- 12-23 Claude: AI팀 #45 시작 프레임 17장으로 광고영상 6편 재렌더·재편집. 60초 가로판 엔드카드에서 검은 띠가 주류 고지 줄을 가리던 문제 수정(assemble.py).
- 12-23 Claude: 스토리보드·Flow 붙여넣기 웹(web/storyboard, web/paste) 재생성(흰 무광 그릇 문구). 광고영상 클립 안내판(claude.ai 아티팩트) 전달, 소유자가 Sora·Veo로 클립 제작 예정.
- 12-23 Claude: NOCTURNE 광고영상 엔드카드 영어 줄 아래 번역 추가(소유자 결정), 60초·15초 재편집.
- 12-23 Claude: MUON 광고영상 엔드카드 '無溫 · HOME LIVING' 아래 '무온 · 홈리빙' 추가(소유자 결정), 60초·15초 재편집.
- 12-23 Claude: 첫 실사 클립 N04(Gemini Veo, 소유자 업로드) 반영. assemble.py: Gemini 별 워터마크 자동 지움(delogo), NOCTURNE 60초·15초 재편집.
- 12-28 Claude: 실사 클립 N01·N13(12-23 업로드) 반영, NOCTURNE 60초·15초 재편집. N01 한글 간판 글씨 보임 → 소유자 판단 대기.
- 12-28 Claude: #41 흰 무광 그릇 사진으로 MUON 영상 사진 컷(M02·M07·M10) 재렌더, MUON 60초 재편집, 스토리보드 웹 프레임 갱신.
- 12-28 Claude: claude.ai MUON 캔버스 재동기화(흰 무광 그릇·#40·#42 사진 17장 업로드), 클립 안내판 MUON 시작 사진 3장(M02·M08·M10) 교체.
- 12-30 Claude: AI팀 #52(PR #54) 새 M08 시작 프레임(매끈한 구리 원통 STILL) 반영, MUON 60초·15초 재편집. 스토리보드는 AI팀 시작 프레임이 있으면 그걸 쓰게 함(M06·M08·R02·R05~R08 썸네일 교체).
