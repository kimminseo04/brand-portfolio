# Codex 이어가기 — 브랜드 포트폴리오

## 먼저 읽기

`AGENTS.md`, `CLAUDE.md`, `docs/PROJECT_BRIEF.md`, `docs/COLLABORATION.md`를 읽고 GitHub의 **최신 브랜치·PR·댓글**을 다시 확인한다. 한국어로 보고하고 영어 카피에는 한국어 번역을 붙인다. 확정 문구와 원본을 보존하며, 미확정 제품 정보는 자리표시자로 둔다. NOCTURNE에는 가상 브랜드 고지와 기존 음주 경고 원문을 유지한다. 레퍼런스 사진은 결과물에 넣지 않는다. `main` 직접 푸시와 자동 병합을 하지 않는다.

## 현재 작업 흐름 (2026-12-08)

- [#5](https://github.com/kimminseo04/brand-portfolio/pull/5): 소유자가 보낸 NOCTURNE 시네마틱 레퍼런스 4장과 브리프. 분위기 참고용이다.
- [#7](https://github.com/kimminseo04/brand-portfolio/pull/7): Claude의 시네마틱 13장. 레퍼런스의 빛·연기·잔을 반영했다. 모바일 라인업과 추천 장면을 수정했으며, **390px STACVORE 추천 제목 잘림**에 관한 최신 Codex 리뷰를 확인해야 한다. 숙성·도수·용량 수치는 main 원본에서 왔지만 브리프의 미확정 정보 규칙과 충돌하므로 소유자 확인 또는 자리표시자가 필요하다.
- [#6](https://github.com/kimminseo04/brand-portfolio/pull/6): GPT의 독립 비교 시안 4장과 PNG. Claude가 렌더링·리뷰했고 고지·워드마크·라벨·카드 가림 수정 뒤 재확인했다. 시각 방향 비교용이다.
- [#9](https://github.com/kimminseo04/brand-portfolio/pull/9): #7을 기준으로 한 세 브랜드 28점 통합 전시. Claude가 Chromium 1440px·390px에서 28개 iframe·28개 원본 링크·웹폰트·주류 고지를 확인했다. #7이 더 갱신되면 최신 커밋을 #9에 동기화하고 보드 크기를 다시 확인한다. 소유자가 보는 본문은 최종 승인 전 제안이다.
- [#8](https://github.com/kimminseo04/brand-portfolio/pull/8): 세 브랜드 60초 본편·15초 숏컷의 장면표와 한영 Flow 프롬프트. **영상 파일과 시작 이미지는 아직 없다.**
- [#2](https://github.com/kimminseo04/brand-portfolio/pull/2): 개인 Windows 노트북에서 구독 계정으로 실행할 협업 대기열 초안. `tools/check_environment.ps1`을 추가했고 현재 환경에서는 `gh`, `python`, `claude` 명령 부재로 안전하게 중단된다. 노트북 실계정 종단 테스트, 비용 차단·이미지 생성·실패 재개·PR 중복 방지는 미검증이다. 자동 감시는 켜지지 않았다.
- [#1](https://github.com/kimminseo04/brand-portfolio/pull/1), [#3](https://github.com/kimminseo04/brand-portfolio/pull/3): 초기 방향·카피 후보와 Liner Notes 비교 시안. #9의 시네마틱 전시와 중복 병합하지 않는다.
- [#4](https://github.com/kimminseo04/brand-portfolio/pull/4): 초기 Liner Notes 전시 초안. #9가 시네마틱 전시를 맡아 중복되지 않도록 정리한다.

## 다음 순서

1. #7의 모바일 추천 제목과 미확정 수치 결론을 반영하고 생성기→캔버스→preview를 재검증한다. Claude의 새 커밋을 #9에 동기화한다.
2. #9의 전시 소개문과 #6/#7 시각 방향은 소유자 최종 검토 대상으로 정리한다. 자동 병합하지 않는다.
3. #8의 시작 이미지를 실제 파일로 제작하고, 구독·크레딧 범위가 확인된 도구로 영상 3편과 숏컷 3편을 만든다. 실제 파일이 있을 때만 납품으로 기록한다.
4. #2는 필수 CLI와 구독 로그인·비용 차단 확인 후에만 노트북에서 종단 시험한다. 추가 API 결제 경로를 사용하지 않는다.
