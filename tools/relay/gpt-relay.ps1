<#
  GPT relay for brand-portfolio (Windows, PowerShell 5+).

  Watches the open pull requests. When a new comment starts with [Claude] or has no tag
  (= written by the owner), it runs one non-interactive Codex turn (`codex exec`) on GPT's
  branch, then commits/pushes GPT's changes and posts GPT's reply as a [GPT] comment.

  Codex stays in its sandbox (workspace-write, no network): this script does all GitHub I/O.
  Codex runs on the owner's ChatGPT plan login -- no paid API key is used.

  Stop: create the file  %LOCALAPPDATA%\brand-relay\STOP  or press Ctrl+C.
#>
param(
  [string]$Repo = 'kimminseo04/brand-portfolio',
  [string]$Workdir = (Resolve-Path "$PSScriptRoot\..\..").Path,
  [string]$Branch = 'gpt/photoreal-assets',
  [int]$IntervalSec = 120,
  [int]$MaxRunsPerDay = 20,
  [switch]$Once
)

$ErrorActionPreference = 'Stop'
$Utf8 = New-Object System.Text.UTF8Encoding $false   # UTF-8 without BOM (a BOM before [GPT] would break tag detection)
[Console]::OutputEncoding = $Utf8
$OutputEncoding = $Utf8

$StateDir = Join-Path $env:LOCALAPPDATA 'brand-relay'
New-Item -ItemType Directory -Force -Path $StateDir | Out-Null
$StateFile = Join-Path $StateDir 'state.json'
$StopFile = Join-Path $StateDir 'STOP'
$LogFile = Join-Path $StateDir 'relay.log'
$PromptFile = Join-Path $PSScriptRoot 'codex-turn.md'
$ReplyFile = Join-Path $Workdir '.relay\reply.md'

function Log($m) { $l = '{0:yyyy-MM-dd HH:mm:ss}  {1}' -f (Get-Date), $m; Write-Host $l; Add-Content -Path $LogFile -Value $l -Encoding UTF8 }

# PowerShell names are case-insensitive: call git.exe, or 'git' would resolve to this function and recurse forever
function Git { & git.exe @args; if ($LASTEXITCODE) { throw "git $($args -join ' ') failed ($LASTEXITCODE)" } }

function Need($cmd) { if (-not (Get-Command $cmd -ErrorAction SilentlyContinue)) { throw "'$cmd' not found. See docs/AUTOMATION.md" } }
Need gh; Need git.exe; Need codex

function Load-State {
  if (Test-Path $StateFile) { $s = Get-Content $StateFile -Raw -Encoding UTF8 | ConvertFrom-Json } else { $s = $null }
  $h = @{ seen = @{}; day = ''; runs = 0 }
  if ($s) {
    $h.day = $s.day; $h.runs = [int]$s.runs
    if ($s.seen) { $s.seen.PSObject.Properties | ForEach-Object { $h.seen[$_.Name] = [long]$_.Value } }
  }
  return $h
}
function Save-State($h) { [IO.File]::WriteAllText($StateFile, ($h | ConvertTo-Json -Depth 5), $Utf8) }

function Tag($body) {
  $b = $body.TrimStart([char]0xFEFF, ' ', "`t", "`r", "`n")
  if ($b.StartsWith('[GPT]')) { return 'gpt' }
  if ($b.StartsWith('[Claude]')) { return 'claude' }
  if ($b.StartsWith('[Gemini]')) { return 'gemini' }
  if ($b.StartsWith('[AI-Team]')) { return 'gpt' }   # status lines from tools/ai-team: nothing to answer
  # a Claude reply that forgot its tag still carries the Claude Code footer: do not mistake it for the owner
  if ($b -match '(?i)Generated (by|with) \[Claude Code\]') { return 'claude' }
  return 'owner'
}

function Run-Turn($pr, $items) {
  Push-Location $Workdir
  try {
    if (git.exe status --porcelain -- . ':!.relay') { throw "uncommitted changes in $Workdir; clean it before the relay runs" }
    Git fetch -q origin
    Git checkout -q $Branch
    Git pull -q --ff-only origin $Branch
    New-Item -ItemType Directory -Force -Path (Split-Path $ReplyFile) | Out-Null
    if (Test-Path $ReplyFile) { Remove-Item $ReplyFile }

    $msgs = ($items | ForEach-Object {
      $who = @{ claude = 'Claude'; gemini = 'Gemini (reviewer)'; owner = 'OWNER (the human)' }[(Tag $_.body)]
      $txt = $_.body; if ($txt.Length -gt 6000) { $txt = $txt.Substring(0, 6000) + ' ...(cut)' }
      "--- comment $($_.id) from $who on PR #$pr`n$txt"
    }) -join "`n`n"
    $prompt = (Get-Content $PromptFile -Raw -Encoding UTF8).Replace('{{PR}}', "$pr").Replace('{{BRANCH}}', $Branch).Replace('{{MESSAGES}}', $msgs)

    Log "codex turn for PR #$pr ($($items.Count) new comment(s))"
    # prompt goes through stdin ('-'): PowerShell 5.1 mangles quotes in long native arguments
    # 2>&1 on a native command turns stderr lines into errors under 'Stop' in PowerShell 5.1, so relax it here
    $ErrorActionPreference = 'Continue'
    $prompt | codex exec --sandbox workspace-write --skip-git-repo-check -C $Workdir - 2>&1 | ForEach-Object { "$_" } | Out-File -FilePath (Join-Path $StateDir 'last-codex.txt') -Encoding UTF8
    $codexExit = $LASTEXITCODE
    $ErrorActionPreference = 'Stop'
    Log "codex exited with $codexExit"


    Git add -A -- . ':!.relay'
    $changed = git.exe status --porcelain -- . ':!.relay'
    if ($changed) {
      Git -c user.name=kimminseo04 -c user.email=kimminseo04@users.noreply.github.com commit -q -m "GPT relay: reply to PR #$pr"
      Git push -q origin $Branch
      Log "pushed GPT changes to $Branch"
    }
    if (Test-Path $ReplyFile) {
      $body = (Get-Content $ReplyFile -Raw -Encoding UTF8).TrimStart([char]0xFEFF, ' ', "`t", "`r", "`n")
      if (-not $body.StartsWith('[GPT]')) { $body = "[GPT] $body" }
      [IO.File]::WriteAllText($ReplyFile, $body, $Utf8)
      gh pr comment $pr -R $Repo --body-file $ReplyFile | Out-Null
      if ($LASTEXITCODE) { throw "gh pr comment failed ($LASTEXITCODE)" }
      Log "posted [GPT] reply on PR #$pr"
    } else { Log "codex wrote no reply for PR #$pr" }
  } finally { Pop-Location }
}

Log "relay started: repo=$Repo branch=$Branch every ${IntervalSec}s, max $MaxRunsPerDay turns/day"
$first = $true
while ($true) {
  if (Test-Path $StopFile) { Log 'STOP file found, exiting'; break }
  $st = Load-State
  $today = (Get-Date).ToString('yyyy-MM-dd')
  if ($st.day -ne $today) { $st.day = $today; $st.runs = 0 }

  $prs = gh pr list -R $Repo --state open --json number | ConvertFrom-Json
  foreach ($p in $prs) {
    $n = "$($p.number)"
    $all = @(gh api --paginate "repos/$Repo/issues/$n/comments?per_page=100" --jq '.[] | {id, body}' | ForEach-Object { $_ | ConvertFrom-Json })
    $all = @($all | Sort-Object { [long]$_.id })
    if (-not $st.seen.ContainsKey($n)) {
      # first time we see this PR: start after its newest comment, do not replay history
      $st.seen[$n] = if ($all.Count) { [long]$all[-1].id } else { 0 }
      continue
    }
    $new = @($all | Where-Object { [long]$_.id -gt $st.seen[$n] })
    if (-not $new.Count) { continue }
    $st.seen[$n] = [long]$new[-1].id
    $todo = @($new | Where-Object { (Tag $_.body) -ne 'gpt' })
    if (-not $todo.Count) { continue }
    if ($todo | Where-Object { $_.body -match '\[STOP\]' }) { Log "[STOP] on PR #$n, exiting"; Save-State $st; exit 0 }
    if ($st.runs -ge $MaxRunsPerDay) { Log "daily limit $MaxRunsPerDay reached, skipping PR #$n"; continue }
    $st.runs++
    Save-State $st
    try { Run-Turn $n $todo } catch { Log "turn failed: $_" }
  }
  Save-State $st
  if ($Once) { break }
  if ($first) { Log 'baseline saved; now waiting for new comments'; $first = $false }
  Start-Sleep -Seconds $IntervalSec
}
