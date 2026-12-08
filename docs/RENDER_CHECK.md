# 렌더링 점검 (2026-12-08, 1차)

`python3 tools/preview.py && node tools/screenshot.js . shots/` — Chromium, 아트보드 실제 크기.

- 28개 아트보드 모두 가로 넘침·텍스트 잘림 없음 (자동 검사 + 눈 확인).
- 배너·카드뉴스는 지정 크기와 정확히 일치.
- 세로가 긴 페이지는 내용이 캔버스 프레임보다 짧아 아래에 빈 공간이 남음 → `canvas.json`의 높이를 내용에 맞추면 됨.

| 아트보드 | 캔버스 높이 | 실제 내용 |
|---|---|---|
| nocturne/Detail_Stacvore | 4700 | 3703 |
| nocturne/Landing | 3900 | 3656 |
| muon/Detail_SlowSupper | 4300 | 3967 |
| muon/Landing | 3500 | 3337 |
| ranok/Detail_Ranok | 7600 | 7532 |
| ranok/Landing | 5300 | 5126 |

NOCTURNE은 리디자인 예정이라 높이 조정은 그때 함께 해요.
