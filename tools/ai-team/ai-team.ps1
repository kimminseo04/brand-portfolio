<#
  AI team for brand-portfolio (Windows, PowerShell 5+).

  The owner opens a GitHub issue with the label "ai-team". This script, running on the owner's PC,
  makes Claude, GPT and Gemini work on it in turns until the reviewers approve (or MaxRounds):

    Claude (claude -p)   plans, splits the work, writes code, writes prompts for the others, edits video (ffmpeg)
    GPT    (codex exec)  makes images when it can, reviews, fixes what it finds
    Gemini (gemini -p)   reviews (read-only), points out fixes, plans/reviews video cuts

  Every step is committed to branch ai/issue-<n>, reported as a [Claude]/[GPT]/[Gemini] comment on the issue,
  and the result is opened as a pull request into the base branch. Nothing is ever merged by this script.
  A new untagged owner comment on the issue starts another pass with that feedback.

  Each AI runs on the owner's own login (Claude plan, ChatGPT plan, Google account): no API keys here.
  Stop: create %LOCALAPPDATA%\ai-team\STOP, or Ctrl+C.
#>
param(
  [string]$Repo = 'kimminseo04/brand-portfolio',
  [string]$Owner = 'kimminseo04',
  [string]$Workdir = "$HOME\ai-team-work",
  [string]$Base = 'review/all',
  [string]$Label = 'ai-team',
  [int]$MaxRounds = 3,
  [int]$MaxJobsPerDay = 30,   # runaway guard only; each AI's own plan limits still apply
  [int]$IntervalSec = 120,
  [switch]$Once
)

$ErrorActionPreference = 'Stop'
$Utf8 = New-Object System.Text.UTF8Encoding $false
[Console]::OutputEncoding = $Utf8
$OutputEncoding = $Utf8
$env:Path = 'C:\Program Files\nodejs;' + [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User') + ";$env:APPDATA\npm"
$env:GEMINI_API_KEY = [Environment]::GetEnvironmentVariable('GEMINI_API_KEY','User')   # saved by set-gemini-key.ps1
$env:GEMINI_CLI_TRUST_WORKSPACE = 'true'   # headless Gemini refuses untrusted folders; it runs read-only (plan mode) here

$StateDir = Join-Path $env:LOCALAPPDATA 'ai-team'
New-Item -ItemType Directory -Force -Path $StateDir | Out-Null
$StateFile = Join-Path $StateDir 'state.json'
$StopFile = Join-Path $StateDir 'STOP'
$LogFile = Join-Path $StateDir 'ai-team.log'
$PromptDir = Join-Path $PSScriptRoot 'prompts'
$Tags = '^\s*\[(Claude|GPT|Gemini|AI-Team)\]'

function Log($m) { $l = '{0:yyyy-MM-dd HH:mm:ss}  {1}' -f (Get-Date), $m; Write-Host $l; Add-Content -Path $LogFile -Value $l -Encoding UTF8 }
# named Invoke-*: a function called Git/Gh would shadow git/gh (PowerShell names are case-insensitive) and recurse
function Invoke-Git { & git.exe @args; if ($LASTEXITCODE) { throw "git $($args -join ' ') failed ($LASTEXITCODE)" } }
function Invoke-Gh {
  $ErrorActionPreference = 'Continue'   # function scope: stderr must not throw under PowerShell 5.1
  $err = Join-Path $StateDir 'gh-stderr.txt'
  $o = & gh.exe @args 2> $err
  if ($LASTEXITCODE) { throw "gh $($args[0]) $($args[1]) failed ($LASTEXITCODE): $((Get-Content $err -Raw -ErrorAction SilentlyContinue))" }
  $o
}
function Need($cmd) { if (-not (Get-Command $cmd -ErrorAction SilentlyContinue)) { throw "'$cmd' not found. See docs/AI_TEAM.md" } }
Need gh.exe; Need git.exe; Need codex.cmd; Need claude.cmd; Need gemini.cmd

function Load-State {
  $h = @{ issues = @{}; day = ''; jobs = 0 }
  if (Test-Path $StateFile) {
    $s = Get-Content $StateFile -Raw -Encoding UTF8 | ConvertFrom-Json
    $h.day = $s.day; $h.jobs = [int]$s.jobs
    if ($s.issues) { $s.issues.PSObject.Properties | ForEach-Object { $h.issues[$_.Name] = [long]$_.Value } }
  }
  return $h
}
function Save-State($h) { [IO.File]::WriteAllText($StateFile, ($h | ConvertTo-Json -Depth 5), $Utf8) }
function Write-Utf8($path, $text) { New-Item -ItemType Directory -Force -Path (Split-Path $path) | Out-Null; [IO.File]::WriteAllText($path, $text, $Utf8) }
function Read-Utf8($path) { if (Test-Path $path) { (Get-Content $path -Raw -Encoding UTF8) } else { '' } }
function Cut($t, $n) { if ($t.Length -gt $n) { $t.Substring(0, $n) + "`n...(생략)" } else { $t } }

function Fill($name, $vars) {
  $t = (Read-Utf8 (Join-Path $PromptDir 'team.md')) + "`n`n" + (Read-Utf8 (Join-Path $PromptDir $name))
  foreach ($k in $vars.Keys) { $t = $t.Replace('{{' + $k + '}}', [string]$vars[$k]) }
  return $t
}

function Comment($n, $body) {
  $f = Join-Path $StateDir 'comment.md'
  Write-Utf8 $f (Cut $body 60000)
  Invoke-Gh issue comment $n -R $Repo --body-file $f | Out-Null
}

function Save-Work($n, $msg) {
  Invoke-Git add -A
  if (git.exe status --porcelain) {
    Invoke-Git -c user.name=$Owner -c "user.email=$Owner@users.noreply.github.com" commit -q -m $msg
    Invoke-Git push -q -u origin "ai/issue-$n"
  }
}

function Changed-Files { $ErrorActionPreference = 'Continue'; @(git.exe diff --name-only "origin/$Base...HEAD" 2>$null | Where-Object { $_ -and $_ -notmatch '^\.ai-team/' }) }

# one AI turn: the prompt goes through stdin (PowerShell 5.1 mangles quotes in long native arguments)
function Run-Agent($who, $prompt, $dir) {
  $out = Join-Path $dir "$($who.ToLower())-output.txt"
  $ErrorActionPreference = 'Continue'
  switch ($who) {
    'Claude' { $prompt | & claude.cmd -p --permission-mode acceptEdits --permission-prompts none --allowedTools Read Edit Write Glob Grep 'Bash(ffmpeg:*)' 'Bash(ffprobe:*)' 'Bash(node:*)' 'Bash(python:*)' 'Bash(py:*)' 'Bash(git status:*)' 'Bash(git diff:*)' 'Bash(git log:*)' 2>&1 | ForEach-Object { "$_" } | Out-File -FilePath $out -Encoding UTF8 }
    'GPT'    { $prompt | & codex.cmd exec --sandbox workspace-write --skip-git-repo-check -C $Workdir - 2>&1 | ForEach-Object { "$_" } | Out-File -FilePath $out -Encoding UTF8 }
    'Gemini' { $prompt | & gemini.cmd -p 'Follow the instructions above. Reply with the review only.' --approval-mode plan 2>&1 | ForEach-Object { "$_" } | Out-File -FilePath $out -Encoding UTF8 }
  }
  $code = $LASTEXITCODE
  $ErrorActionPreference = 'Stop'
  Log "$who exited with $code"
  # a usage limit is not a result: stop the job so it is retried later instead of burning the remaining rounds
  if ($code -and (Read-Utf8 $out) -match "(hit your .{0,20}limit|exceeded your current quota|rate limit|usage limit)") { throw "LIMIT: $who usage limit" }
  return $code
}

function Verdict($text) { if ($text -match 'VERDICT:\s*(APPROVE|CHANGES|DONE)') { $Matches[1] } else { 'CHANGES' } }

function Report($n, $who, $note, $fallbackFile) {
  $t = (Read-Utf8 $note).Trim()
  if (-not $t) { $t = "[$who] 이번 턴의 보고서를 남기지 못했습니다. 실행 기록 끝부분:`n``````n" + (Cut ((Read-Utf8 $fallbackFile).Trim()) 3000) + "`n``````" }
  if ($t -notmatch "^\[$who\]") { $t = "[$who] $t" }
  Comment $n $t
  return $t
}

function Run-Job($issue, $feedback) {
  $n = $issue.number
  $br = "ai/issue-$n"
  if (-not (Test-Path $Workdir)) { Invoke-Git clone -q "https://github.com/$Repo.git" $Workdir }
  Push-Location $Workdir
  try {
    Invoke-Git fetch -q origin
    Invoke-Git reset -q --hard
    Invoke-Git clean -fdq
    $ErrorActionPreference = 'Continue'
    git.exe ls-remote --exit-code --heads origin $br *> $null
    $ErrorActionPreference = 'Stop'
    if ($LASTEXITCODE -eq 0) { Invoke-Git checkout -q -B $br "origin/$br" } else { Invoke-Git checkout -q -B $br "origin/$Base" }

    $rel = ".ai-team/issue-$n"
    $dir = Join-Path $Workdir $rel
    New-Item -ItemType Directory -Force -Path $dir | Out-Null
    $req = "# $($issue.title)`n`n$($issue.body)"
    if ($feedback) { $req += "`n`n## 소유자 추가 요청`n$feedback" }
    Write-Utf8 (Join-Path $dir 'request.md') $req
    $vars = @{ ISSUE = $n; DIR = $rel; BASE = $Base; MAXROUNDS = $MaxRounds; ROUND = 1; FILES = '' }

    Comment $n "[AI-Team] 작업을 시작합니다. 브랜치 ``$br``, 최대 $MaxRounds 라운드. 흐름: Claude 기획·구현 → GPT 작업·검토 → Gemini 검토 → (필요하면) Claude 반영 → 반복. 멈추려면 이 이슈에 ``[STOP]``을 남기세요."

    $round = 1
    $vars.ROUND = $round
    $note = Join-Path $dir 'claude.md'; Remove-Item $note -ErrorAction SilentlyContinue
    Run-Agent 'Claude' (Fill 'claude-plan.md' $vars) $dir | Out-Null
    Save-Work $n "AI팀 #${n}: Claude 기획·구현 (라운드 $round)"
    Report $n 'Claude' $note (Join-Path $dir 'claude-output.txt') | Out-Null

    $final = ''
    while ($true) {
      if (Test-Path $StopFile) { Log 'STOP file found'; break }
      $vars.ROUND = $round
      $vars.FILES = ((Changed-Files) -join "`n")

      $note = Join-Path $dir 'gpt.md'; Remove-Item $note -ErrorAction SilentlyContinue
      Run-Agent 'GPT' (Fill 'gpt-turn.md' $vars) $dir | Out-Null
      Save-Work $n "AI팀 #${n}: GPT 작업·검토 (라운드 $round)"
      $g = Report $n 'GPT' $note (Join-Path $dir 'gpt-output.txt')

      $vars.FILES = ((Changed-Files) -join "`n")
      $imgs = @(Changed-Files | Where-Object { $_ -match '\.(jpg|jpeg|png|webp)$' } | Select-Object -First 6)
      $vars.IMAGES = if ($imgs.Count) { ($imgs | ForEach-Object { "@$_" }) -join "`n" } else { '(이번 작업에서 바뀐 이미지 없음)' }
      Run-Agent 'Gemini' (Fill 'gemini-review.md' $vars) $dir | Out-Null
      # drop Gemini CLI's own console notices (colour support, ripgrep) from the review text
      $raw = ((Read-Utf8 (Join-Path $dir 'gemini-output.txt')) -split "`r?`n" | Where-Object { $_ -notmatch '^(Warning: 256-color|Ripgrep is not available|Loaded cached credentials)' }) -join "`n"
      $raw = ($raw.Trim() -replace '^\[Gemini\]\s*\[Gemini\]', '[Gemini]')
      Write-Utf8 (Join-Path $dir 'gemini.md') $raw
      Save-Work $n "AI팀 #${n}: Gemini 검토 (라운드 $round)"
      $m = Report $n 'Gemini' (Join-Path $dir 'gemini.md') (Join-Path $dir 'gemini-output.txt')

      $vg = Verdict $g; $vm = Verdict $m
      Log "round $round verdicts: GPT=$vg Gemini=$vm"
      if ($vg -eq 'APPROVE' -and $vm -eq 'APPROVE') { $final = "GPT와 Gemini가 모두 승인했습니다 (라운드 $round)."; break }
      if ($round -ge $MaxRounds) { $final = "최대 $MaxRounds 라운드에 도달했습니다. 남은 지적은 위 댓글을 확인하세요."; break }

      $round++
      $vars.ROUND = $round
      $note = Join-Path $dir 'claude.md'; Remove-Item $note -ErrorAction SilentlyContinue
      Run-Agent 'Claude' (Fill 'claude-integrate.md' $vars) $dir | Out-Null
      Save-Work $n "AI팀 #${n}: Claude 반영 (라운드 $round)"
      Report $n 'Claude' $note (Join-Path $dir 'claude-output.txt') | Out-Null
      # even when Claude says DONE, GPT and Gemini check the result once more before the job ends
    }

    $pr = @(Invoke-Gh pr list -R $Repo --head $br --state open --json url --jq '.[].url')
    if (-not $pr.Count -or -not $pr[0]) {
      $pb = Join-Path $StateDir 'pr-body.md'
      Write-Utf8 $pb "AI팀이 이슈 #$n 을 처리한 결과입니다. 대화 기록은 이슈 #$n 과 ``.ai-team/issue-$n/``에 있습니다.`n`n병합 여부는 소유자가 결정합니다.`n`nCloses #$n"
      $pr = @(Invoke-Gh pr create -R $Repo --base $Base --head $br --title "AI팀: $($issue.title)" --body-file $pb)
    }
    Comment $n "[AI-Team] 끝났습니다. $final`n`n결과 PR: $($pr[-1])`n`n더 고칠 점이 있으면 이 이슈에 태그 없이 댓글을 남기세요. 다음 확인 때 그 내용으로 한 번 더 돌립니다."
  } finally { Pop-Location }
}

Log "ai-team started: repo=$Repo base=$Base label=$Label, every ${IntervalSec}s, max $MaxJobsPerDay jobs/day, $MaxRounds rounds/job"
# create the label if missing ("already exists" on stderr is fine; under 'Stop' PowerShell 5.1 would throw on it)
$ErrorActionPreference = 'Continue'
& gh.exe label create $Label -R $Repo --color 5319E7 --description 'AI팀(Claude·GPT·Gemini) 자동 작업' 2>&1 | Out-Null
$ErrorActionPreference = 'Stop'
while ($true) {
  if (Test-Path $StopFile) { Log 'STOP file found, exiting'; break }
  $st = Load-State
  $today = (Get-Date).ToString('yyyy-MM-dd')
  if ($st.day -ne $today) { $st.day = $today; $st.jobs = 0 }

  try {
  $issues = @(Invoke-Gh issue list -R $Repo --label $Label --state open --author $Owner --json 'number,title,body' --limit 30 | ConvertFrom-Json | ForEach-Object { $_ })   # PowerShell 5.1 keeps a JSON array as one object: unroll it
  foreach ($is in $issues) {
    $k = "$($is.number)"
    $all = @(Invoke-Gh api --paginate "repos/$Repo/issues/$k/comments?per_page=100" --jq '.[] | {id, body, user: .user.login}' | ForEach-Object { $_ | ConvertFrom-Json } | Sort-Object { [long]$_.id })
    $last = if ($all.Count) { [long]$all[-1].id } else { 0 }
    $feedback = ''
    if ($st.issues.ContainsKey($k)) {
      $new = @($all | Where-Object { [long]$_.id -gt $st.issues[$k] -and $_.user -eq $Owner -and $_.body -notmatch $Tags })
      if (-not $new.Count) { continue }
      if ($new | Where-Object { $_.body -match '\[STOP\]' }) { $st.issues[$k] = $last; Log "[STOP] on issue #$k"; continue }
      $feedback = ($new | ForEach-Object { $_.body }) -join "`n`n---`n`n"
    }
    if ($st.jobs -ge $MaxJobsPerDay) { Log "daily limit $MaxJobsPerDay reached, issue #$k waits"; continue }
    $st.jobs++
    $st.issues[$k] = $last
    Save-State $st
    Log "job for issue #$k$(if ($feedback) { ' (owner feedback)' })"
    try { Run-Job $is $feedback } catch {
      if ("$_" -like 'LIMIT:*') {
        # forget this pass so the issue is picked up again, then wait before trying anything else
        $st.issues.Remove($k); $st.jobs--; Save-State $st
        Log "$_ on issue #$k; retrying in 30 min"
        try { Comment $k "[AI-Team] $("$_".Substring(6).Trim()) 에 걸려 잠시 멈춥니다. 30분 뒤 이 이슈를 처음부터 다시 진행합니다." } catch {}
        Start-Sleep -Seconds 1800
        break
      }
      Log "job failed: $_"; try { Comment $k "[AI-Team] 작업 중 오류로 멈췄습니다: $_" } catch {}
    }
    # comments we posted during the job are ours: start the next look after them
    $after = @(Invoke-Gh api --paginate "repos/$Repo/issues/$k/comments?per_page=100" --jq '.[].id')
    if ($after.Count) { $st.issues[$k] = [long]($after | Sort-Object { [long]$_ } | Select-Object -Last 1) }
    Save-State $st
  }
  } catch { Log "check failed, will retry: $_" }   # a network or GitHub hiccup must not stop the always-on loop
  Save-State $st
  if ($Once) { break }
  Start-Sleep -Seconds $IntervalSec
}
