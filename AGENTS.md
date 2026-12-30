# AGENTS.md — GPT(ChatGPT·Codex)용 작업 안내

이 저장소는 **Claude와 GPT가 함께 작업**하는 브랜드 포트폴리오예요. 작업 전 아래를 먼저 읽어주세요.

**새 채팅이면 `docs/GPT_START.md`부터 읽어 주세요** (최종본 위치·규칙·남은 일·시작 방법). 기준 브랜치는 `review/all`이에요 (`main`은 오래됨).

0. `docs/STATUS.md` — 현황판: 세션 명부, 브랜치 잠금, 우선순위, 남은 일 (가장 먼저)
1. `docs/PROJECT_BRIEF.md` — 확정 카피·색·폰트, 버린 아이디어 (다시 제안 금지)
2. `docs/COLLABORATION.md` — 역할 분담, 브랜치·PR 규칙, 작업 로그
3. `CLAUDE.md` — 소유자 작업 규칙 (아래 요약은 GPT에게도 똑같이 적용)

## 꼭 지킬 규칙
- 답변·PR 설명은 한국어. 영어 카피 옆에는 항상 한국어 번역.
- 크리스마스 버전 금지.
- 가격·도수·용량·숙박 정보는 `docs/FACTS.md`를 따름 (2026-12-10 소유자 결정). 거기 없는 값은 지어내지 말고 `[00]` 자리표시자.
- 주류 페이지에는 가상 브랜드 고지 + 음주 경고 문구 유지.
- 확정 카피를 임의로 바꾸지 않기. 새 카피는 **후보 여러 개 + 번역**으로 제안하고 소유자가 고름.
- 레퍼런스 이미지(`references/`)는 분위기 참고용 — 결과물에 넣지 않기.
- MUON·RANOK 아트보드는 생성기(`generators/`)를 고친 뒤 실행. 생성된 `.dc.html`을 직접 고치지 않기.

## 명령
```
python3 generators/muon/build.py
python3 generators/ranok/rbuild.py
python3 tools/preview.py          # preview/ 생성
node tools/screenshot.js . shots/ # 렌더링 점검 (Playwright 필요)
```

## 작업 방식
- `main`에 직접 푸시하지 말고 `gpt/<주제>` 브랜치 → `review/all`로 PR. 연락은 PR #12 댓글에 `[GPT]` 태그.
- 끝나면 `docs/COLLABORATION.md`의 작업 로그에 한 줄 추가.
