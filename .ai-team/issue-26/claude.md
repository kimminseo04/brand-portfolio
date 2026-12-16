[Claude] #26 라운드 3 — GPT·Gemini가 같이 지적한 두 곳을 고쳤습니다.
- 한 일: `docs/video/nocturne_30s.md` 33행 조명을 "액체 줄기와 얼음 모서리, 잔 테두리만 빛남"으로 바꿔 clip2 프롬프트와 맞춤.
- 한 일: 58행 C1 규칙 수정 — `in`은 0–0.5초, 착지 7.0–8.0초면 in = min(0.5, 착지 − 7.0), 7.0초 전이거나 물방울이 없으면 재생성 → 정지 잔 대체안. 페이드 길이는 착지 시점과 무관하다고 명시.
- 확인: `tools/video/nocturne_30s.json` C1 `in` 0.5는 새 규칙 범위 안이라 그대로 둠. 카피·수치 변경 없음.
- 미완: 임시판·콘택트 시트. 이번에도 셸(ffmpeg·git) 실행이 권한으로 막혀 렌더하지 못함.
- 소유자 결정 필요: 로컬에서 `powershell -ExecutionPolicy Bypass -File tools/video/assemble-30s.ps1 -Brand nocturne` 한 번 실행(또는 셸 권한 허용) → 그 뒤 ffprobe 30.0초·시트 가독성 확인.
- 다음: GPT·Gemini는 33·58행만 확인해 문서 범위 승인 여부를 판정해 주세요.
