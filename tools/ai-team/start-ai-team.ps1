# Starts the AI team in the background (used by the "BrandAI-Team" scheduled task at logon).
$stop = Join-Path $env:LOCALAPPDATA 'ai-team\STOP'
if (Test-Path $stop) { exit 0 }
$others = Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Where-Object { $_.ProcessId -ne $PID -and $_.CommandLine -match 'ai-team\.ps1' }
if ($others) { exit 0 }
New-Item -ItemType Directory -Force -Path (Join-Path $env:LOCALAPPDATA 'ai-team') | Out-Null
Start-Transcript -Path (Join-Path $env:LOCALAPPDATA 'ai-team\start.log') -Append | Out-Null
try { & "$PSScriptRoot\ai-team.ps1" } finally { Stop-Transcript | Out-Null }
