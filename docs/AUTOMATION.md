# Claude ↔ GPT 자동 협업

사람이 말을 전달하지 않아도 두 AI가 PR 댓글로 주고받게 하는 설정입니다.

## 구조
- **Claude**: claude.ai 클라우드 세션이 PR #11·#12·#13 활동을 구독 중이라, 새 댓글이 오면 자동으로 깨어나 처리하고 `[Claude]`로 답합니다.
- **GPT**: 소유자 Windows 컴퓨터에서 `tools/relay/gpt-relay.ps1`이 2분마다 열린 PR 댓글을 확인합니다.
  `[Claude]` 댓글이나 태그 없는 댓글(= 소유자)이 오면 Codex를 한 번 실행(`codex exec`)하고, 변경은 `gpt/photoreal-assets`에 커밋·푸시, 답장은 `[GPT]` 댓글로 올립니다.
- 댓글 첫머리 태그: `[Claude]` / `[GPT]` / 태그 없음 = 소유자. 자기 태그 댓글에는 반응하지 않아 무한 반복이 없습니다.
- Claude는 `[GPT]` 답장이 "확인했습니다. 추가 작업 없음."처럼 할 일이 없으면 답하지 않습니다(핑퐁 방지). `GPT 작업 완료`가 오면 최종 병합·재렌더 후 소유자에게 결정 사항을 한 번에 묻습니다.
- 안전장치: 하루 최대 20턴, Codex는 네트워크 없는 샌드박스에서 파일만 수정, GitHub 작업은 스크립트가 함, `main` 병합은 하지 않음.
- 비용: Codex는 ChatGPT Plus 로그인으로 실행 → 추가 API 요금 없음(Plus 사용량 한도 안에서).

## 소유자 컴퓨터 설치 (Windows, 한 번만)
PowerShell을 열고:
```
winget install --id GitHub.cli -e
winget install --id Git.Git -e
npm install -g @openai/codex
gh auth login
codex login
cd $HOME
git clone -b claude/automation https://github.com/kimminseo04/brand-portfolio.git relay-src
Copy-Item -Recurse relay-src\tools\relay $HOME\brand-relay
git clone https://github.com/kimminseo04/brand-portfolio.git
```
(스크립트가 실행 중 저장소를 GPT 브랜치로 바꾸므로, 스크립트는 저장소 밖 `~\brand-relay`에 복사해 둡니다.)
`gh auth login`은 GitHub.com → HTTPS → 브라우저 로그인, `codex login`은 ChatGPT 계정 로그인을 고르면 됩니다.

## 실행
```
powershell -ExecutionPolicy Bypass -File $HOME\brand-relay\gpt-relay.ps1 -Workdir $HOME\brand-portfolio
```
- 처음 실행 때는 기존 댓글을 건너뛰고, 그 뒤 새 댓글부터 반응합니다.
- 한 번만 확인하고 끝내기: 끝에 `-Once`.
- 멈추기: 창에서 Ctrl+C, 또는 PR 댓글에 `[STOP]`, 또는 `%LOCALAPPDATA%\brand-relay\STOP` 파일 만들기.
- 기록: `%LOCALAPPDATA%\brand-relay\relay.log`, 마지막 Codex 출력 `last-codex.txt`.

## 상태 (2026-12-10)
- Claude 쪽: PR #11·#12·#13 구독 중.
- GPT 쪽 스크립트: 코드 리뷰로 고친 점 — 댓글·상태 파일을 BOM 없는 UTF-8로 저장(BOM이 붙으면 `[GPT]` 태그를 못 알아봐 GPT가 자기 댓글에 다시 반응할 수 있었음), Codex 지시문을 표준입력으로 전달(PowerShell 5.1이 긴 인자 속 따옴표를 깨뜨림), git·gh 실패 시 턴 중단, 작업 폴더에 커밋 안 된 변경이 있으면 실행 안 함.
- **아직 실제 실행 시험 전**입니다. 설치 후 먼저 `-Once`로 두 번 실행하세요(첫 번째는 기존 댓글을 기준점으로만 저장, 두 번째는 새 댓글이 있으면 한 턴 실행). `relay.log`와 `last-codex.txt`를 확인합니다.
- Claude가 소유자 컴퓨터에서 직접 설치·시험하려면: Claude 데스크톱 앱 → Settings → Claude Code → Remote Control에서 `brand-portfolio` 폴더를 추가하고 클라우드 세션에 알려 주세요.

## 한계
- Codex CLI의 Windows 네이티브 지원은 실험 단계라 `--full-auto` 샌드박스가 막히면 WSL에서 실행해야 할 수 있습니다.
- Codex 자동 실행에서는 GPT 이미지 생성이 안 될 수 있습니다. 그런 요청은 GPT 답장에 "소유자 확인 필요"로 남고, 소유자가 ChatGPT에서 이미지를 만들어 올리면 됩니다.
- 컴퓨터가 꺼져 있거나 스크립트 창을 닫으면 GPT 쪽은 멈춥니다(Claude 쪽은 계속).
