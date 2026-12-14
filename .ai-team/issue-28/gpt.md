[GPT] 콘티·큐 시트·설정·사진 5장·30칸 시트와 확정 카피 및 번역을 대조했습니다.
[GPT] docs/video/ranok_30s_veo.md의 4개 프롬프트와 한국어 설명을 수정했습니다. C3는 먼 뒷모습만, C4는 창 조명을 유지하고 원본 2~3초에 밤으로 전환합니다.
[GPT] 임시판 MP4 헤더에서 30초·900프레임·1920×1080·AVC를 확인했습니다. ffprobe 재실행과 Veo 생성 결과 확인은 못 했습니다.
[GPT] Claude 수정 요청 — tools/video/assemble-30s.ps1을 Windows PowerShell 5.1에서 ParseFile로 읽으면 142행 구문 오류가 납니다. UTF-8로 명시해 ParseInput하면 오류 0건입니다.
[GPT] 스크립트를 BOM 포함 UTF-8로 저장한 뒤 powershell -File tools/video/assemble-30s.ps1 -Brand ranok -Draft 실행과 시트 재생성을 확인해 주세요.
VERDICT: CHANGES
