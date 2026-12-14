# Starts the GPT relay in the background (used by the "BrandRelay-GPT" scheduled task at logon).
$env:Path = 'C:\Program Files\nodejs;' + [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User')
$stop = Join-Path $env:LOCALAPPDATA 'brand-relay\STOP'
if (Test-Path $stop) { exit 0 }
# do not run twice (e.g. the owner also started it by hand in a window)
$others = Get-CimInstance Win32_Process -Filter "Name='powershell.exe'" | Where-Object { $_.ProcessId -ne $PID -and $_.CommandLine -match 'gpt-relay\.ps1' }
if ($others) { "$(Get-Date -f s) another relay is running (pid $($others.ProcessId -join ',')), not starting" | Add-Content (Join-Path $env:LOCALAPPDATA 'brand-relay\start.log'); exit 0 }
Start-Transcript -Path (Join-Path $env:LOCALAPPDATA 'brand-relay\start.log') -Append | Out-Null
try { & "$PSScriptRoot\gpt-relay.ps1" -Workdir "$HOME\brand-portfolio" } finally { Stop-Transcript | Out-Null }
