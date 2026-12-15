# AI팀 자동 협업 (Claude · GPT · Gemini)

소유자가 원하는 작업을 GitHub 이슈로 쓰면, 세 AI가 서로 주고받으며 결과물을 만들고 PR로 가져옵니다.

## 쓰는 법
가장 쉬운 방법: Claude 채팅에 원하는 걸 말하면 Claude가 작업 지시로 정리해 아래 이슈를 대신 올립니다.

직접 올릴 때:
1. GitHub에서 **New issue**를 열고 원하는 작업을 씁니다(휴대폰도 됨).
2. 라벨 **`ai-team`**을 붙입니다.
3. 2분 안에 이 PC의 `tools/ai-team/ai-team.ps1`이 이슈를 가져가 작업을 시작합니다. 진행 상황은 이슈 댓글로 올라옵니다.
4. 끝나면 결과 PR 링크가 댓글로 옵니다. 병합은 소유자가 결정합니다.
5. 더 고칠 점은 같은 이슈에 **태그 없이** 댓글로 쓰면 그 내용으로 한 번 더 돕니다. 멈추려면 `[STOP]`.

## 흐름 (이슈 하나당 최대 3라운드)
1. **Claude** 기획·분담(`plan.md`)·첫 구현, GPT·Gemini에게 줄 프롬프트 작성
2. **GPT** 맡은 일(이미지 등)·검토·직접 수정 → `VERDICT: APPROVE / CHANGES`
3. **Gemini** 읽기 전용 검토(이미지·영상 콘티 포함) → `VERDICT`
4. 둘 다 승인하면 끝. 아니면 **Claude**가 지적을 반영하고 2번부터 다시.

역할은 기본값이고, 더 좋은 결과를 위해 팀이 `plan.md`에서 조정할 수 있습니다.
모든 단계는 브랜치 `ai/issue-<번호>`에 커밋되고, 기록은 `.ai-team/issue-<번호>/`에 남습니다. 결과 PR의 대상은 `review/all`입니다.

## 각 AI가 쓰는 계정 (API 키 없음)
| AI | 도구 | 로그인 |
|---|---|---|
| Claude | Claude Code (`claude -p`) | 소유자 Claude 계정 |
| GPT | Codex (`codex exec`) | 소유자 ChatGPT 계정 |
| Gemini | Gemini CLI (`gemini -p`, 읽기 전용) | 소유자 Gemini API 키(결제 없는 무료 등급, 사용자 환경변수 `GEMINI_API_KEY`). Gemini CLI의 개인 구글 계정 로그인은 Google이 종료함 |

## 한계
- 영상: Gemini Veo는 API 결제가 필요해 쓰지 않습니다. Claude가 ffmpeg로 이미지·사진을 편집해 영상을 만들고 Gemini가 콘티와 결과를 검토합니다.
- GPT 이미지 생성: Codex 자동 실행에서 안 되면 `image-prompts.md`에 프롬프트를 남기고 "소유자 확인 필요"로 알립니다.
- 하루 최대 30건(폭주 방지용 안전장치), 이슈당 최대 3라운드. 실제 한도는 각 AI 구독의 사용량 한도입니다. PC가 꺼져 있으면 멈춥니다.
- 토큰 절약: 필요한 파일만 읽기, 보고 10줄 이내, 라운드 2부터는 바뀐 부분만 검토, 영상은 콘택트 시트로 검토(`prompts/team.md`).

## 설치 (Windows, 한 번만)
`docs/AUTOMATION.md`의 설치에 더해:
```
npm install -g @anthropic-ai/claude-code @google/gemini-cli
winget install --id Gyan.FFmpeg -e
claude      # 처음 한 번 실행해 Claude 계정으로 로그인
Copy-Item -Recurse relay-src\tools\ai-team $HOME\ai-team
powershell -ExecutionPolicy Bypass -File $HOME\ai-team\set-gemini-key.ps1   # Gemini API 키를 붙여 넣으면 확인 후 저장
```
상시 실행은 작업 스케줄러 `BrandAI-Team`(로그온 시 `start-ai-team.ps1`)이 맡습니다. 기록: `%LOCALAPPDATA%\ai-team\ai-team.log`. 멈추기: `%LOCALAPPDATA%\ai-team\STOP` 파일.
