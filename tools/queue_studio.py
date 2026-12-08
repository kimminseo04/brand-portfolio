"""Single-laptop queue. Each issue gets a persistent isolated checkout."""
import json
import subprocess
import sys
import time
from pathlib import Path

from studio import run

REPO = "kimminseo04/brand-portfolio"
ROOT = Path.home() / "portfolio-jobs"


def eligible(issue):
    return (issue["author"]["login"].lower() == "kimminseo04"
            and issue["title"].startswith("[studio] ")
            and bool(issue["body"].strip())
            and issue["lastEditedAt"] is None)


def dispatch(issue):
    number = issue["number"]
    directory = ROOT / str(number)
    if directory.exists():
        return
    run("git", "fetch", "origin", "main")
    directory.mkdir(parents=True)
    checkout = directory / "work"
    try:
        run("git", "worktree", "add", "--detach", str(checkout), "origin/main")
        task = issue["title"] + "\n" + issue["body"]
        with (directory / "run.log").open("wb") as log:
            subprocess.run([sys.executable, "-u", Path(__file__).with_name("studio.py"),
                            str(checkout), str(number)], input=task.encode(),
                           stdout=log, stderr=subprocess.STDOUT, check=True)
        print(f"#{number} 검토 요청 완료", flush=True)
    except (OSError, subprocess.CalledProcessError) as error:
        print(f"#{number} 중단: {error}. 작업 보관 위치 {directory}", flush=True)


def main():
    if run("gh", "repo", "view", "--json", "nameWithOwner", "--jq", ".nameWithOwner").lower() != REPO:
        raise SystemExit("저장소를 확인하세요.")
    query = """query($cursor:String){
      repository(owner:"kimminseo04",name:"brand-portfolio"){
        issues(first:50,after:$cursor,states:OPEN,filterBy:{createdBy:"kimminseo04"}){
          nodes{number title body lastEditedAt author{login}}
          pageInfo{hasNextPage endCursor}
        }
      }
    }"""
    while True:
        try:
            cursor = []
            while True:
                page = json.loads(run("gh", "api", "graphql", "-f", "query=" + query,
                                      *cursor))["data"]["repository"]["issues"]
                for issue in page["nodes"]:
                    if issue["author"] and eligible(issue):
                        dispatch(issue)
                info = page["pageInfo"]
                if not info["hasNextPage"]:
                    break
                cursor = ["-f", "cursor=" + info["endCursor"]]
        except (OSError, subprocess.CalledProcessError, KeyError, ValueError) as error:
            print(f"연결 재시도 예정: {type(error).__name__}", flush=True)
        time.sleep(120)


if __name__ == "__main__":
    main()
