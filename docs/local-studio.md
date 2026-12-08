# Windows 협업 실행

Python 3.10 이상, Git, GitHub CLI, Claude Code CLI, Codex CLI가 필요하다. 저장소 폴더에서 PowerShell을 연다. 최초에 gh auth login, gh auth setup-git, codex login을 실행한다. Codex는 ChatGPT 계정으로 로그인하고 Claude는 claude를 열어 /status에서 Pro 사용을 확인한다. 양쪽 모두 추가 사용량 결제를 끄고 사용자 설정과 프로젝트 설정에 별도 API 공급자가 없는지 확인한다. 스크립트는 대표적인 환경 변수만 검사한다.

이 PR을 반영한 최신 main에서 python tools/studio.py를 실행하고 요청을 한 번 입력한다. 실행 중 PC를 켜 둔다. Claude가 기획과 파일 편집, Codex가 이미지 제작과 검토를 맡는다. 사진은 설치된 Codex가 구독 내장 생성을 지원해야 한다. Claude의 셸 실행은 제한되므로 생성기 실행과 화면 검증이 필요하면 요청에 Codex가 수행하도록 명시한다.

최대 세 차례 검토한다. 통과하면 지정 폴더의 변경을 GitHub에 올리고 최종 PR 주소를 터미널에 표시한다. 실패 시 현재 작업 폴더를 확인한다. 게시할 자료만 전용 작업 복사본에 둔다. 다음 작업은 병합 후 최신 main으로 돌아가 시작한다. 이 채팅의 메시지를 감시하는 기능은 없다.
