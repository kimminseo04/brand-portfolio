"""Run from a clean checkout with Python 3.10+ and subscription logins."""
import os
import shutil
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path




def run(program, *args, prompt=None):
    executable = shutil.which(program)
    if not executable:
        raise SystemExit(f"설치 필요: {program}")
    result = subprocess.run([executable, *args], input=prompt, encoding="utf-8",
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT if program == "codex" and args == ("login", "status") else None, check=True)
    return result.stdout.strip()


def main():
    queued = len(sys.argv) == 3
    os.chdir(sys.argv[1] if queued else Path(__file__).resolve().parents[1])
    if queued:
        sys.stdout.reconfigure(encoding="utf-8")
        sys.stderr.reconfigure(encoding="utf-8")
    if any(os.getenv(key) for key in (
        "OPENAI_API_KEY", "ANTHROPIC_API_KEY", "ANTHROPIC_AUTH_TOKEN",
        "OPENAI_BASE_URL", "ANTHROPIC_BASE_URL",
        "CLAUDE_CODE_USE_BEDROCK", "CLAUDE_CODE_USE_VERTEX", "CLAUDE_CODE_USE_FOUNDRY"
    )):
        raise SystemExit("유료 연결 가능성이 있어 중단했습니다. 구독 로그인 전용 터미널을 사용하세요.")
    run("gh", "auth", "status")
    if "chatgpt" not in run("codex", "login", "status").lower():
        raise SystemExit("codex login에서 ChatGPT로 로그인하세요.")
    if run("git", "status", "--porcelain"):
        raise SystemExit("변경 사항을 먼저 저장하세요.")
    task = sys.stdin.buffer.read().decode() if queued else input("만들 작업을 입력하세요: ").strip()
    if not task:
        return
    branch = "gpt/studio-" + (sys.argv[2] if queued else uuid.uuid4().hex[:10])
    run("git", "switch", "-c", branch)
    rules = ("AGENTS.md, CLAUDE.md, docs의 협업 지침과 브리프를 따르세요. "
             "외부 결제, API 키, 게시, git 변경 명령 금지. 한국어로 보고하세요. 요청: " + task)
    with tempfile.TemporaryDirectory() as folder:
        report = Path(folder) / "review.txt"

        def codex(message, sandbox):
            report.unlink(missing_ok=True)
            run("codex", "exec", "--sandbox", sandbox, "--output-last-message",
                str(report), "-", prompt=rules + "\n" + message)
            return report.read_text(encoding="utf-8").strip()

        def claude(message, edit=False):
            tools = "Read,Glob,Grep,Edit,Write" if edit else "Read,Glob,Grep"
            return run("claude", "-p", "--permission-mode", "acceptEdits" if edit else "dontAsk",
                       "--tools", tools, "--output-format", "text", prompt=rules + "\n" + message)

        feedback = claude("기존 자료를 읽고 제작 계획과 필요한 이미지별 생성 프롬프트를 작성하세요.")
        for turn in range(1, 4):
            print(f"{turn}/3 제작 및 검토 중", flush=True)
            assets = codex("이미지 담당입니다. 필요한 사진은 구독 내장 이미지 도구만 사용해 "
                           "저장소에 저장하세요. 불가능하면 이유를 보고하세요. 영상 도구가 없으면 장면별 시작 이미지 경로, 길이, 카메라 움직임, 한영 Flow 프롬프트와 Gemini 검토 질문을 docs에 작성하세요. 영상 자체가 필수면 미완료로 표시하세요. 이전 의견:\n" + feedback,
                           "workspace-write")
            changes = claude("파일을 직접 구현·수정하고 이미지도 열어 검토하세요. "
                             "변경 경로와 미해결 사항을 보고하세요.\n" + feedback + "\n" + assets, True)
            feedback = codex("파일을 수정하지 말고 변경 파일과 이미지를 직접 검토하고 가능한 검사를 실행하세요. "
                             "필수 이미지 누락, 미검증 요구사항, 오류가 있으면 수정 지시를 작성하세요. "
                             "모든 조건을 확인한 경우에만 첫 줄에 PASS를 쓰세요.\n" + assets + "\n" + changes,
                             "workspace-write")
            print(feedback)
            if feedback.splitlines()[:1] == ["PASS"]:
                break
        else:
            raise SystemExit("검토 미통과. 수정본은 현재 브랜치에 보존했습니다.")
        if run("git", "branch", "--show-current") != branch:
            raise SystemExit("브랜치가 변경되었습니다.")
        folders = [name for name in ("canvases", "generators", "docs", "preview", "site")
                   if Path(name).is_dir()]
        run("git", "add", "-A", "--", *folders)
        if any(not line.startswith(("A  ", "M  ", "D  ", "R  ")) for line in
               run("git", "status", "--porcelain=v1").splitlines()):
            raise SystemExit("예상 범위 밖 파일을 확인하세요.")
        run("git", "diff", "--cached", "--check")
        run("git", "commit", "-m", "포트폴리오 제작 및 상호 검토")
        run("git", "push", "-u", "origin", branch)
        print(run("gh", "pr", "create", "--base", "main", "--head", branch,
                  "--title", "최종 검토 요청 · " + task.splitlines()[0][:65], "--body",
                  (f"Closes #{sys.argv[2]}\n\n" if queued else "") + "## 제작 내용\n" + changes + "\n\n## 검토 결과\n" + feedback +
                  "\n\n소유자가 결과물을 확인하고 병합해 주세요."))


if __name__ == "__main__":
    main()
