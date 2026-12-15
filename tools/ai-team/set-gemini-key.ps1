# Saves the owner's Gemini API key for Gemini CLI (user environment variable GEMINI_API_KEY) and checks that it works.
# The key is typed by the owner here; it is never written into the repository.
$s = Read-Host -AsSecureString 'Gemini API 키를 붙여 넣고 Enter (마우스 오른쪽 클릭 = 붙여넣기)'
$raw = [Runtime.InteropServices.Marshal]::PtrToStringAuto([Runtime.InteropServices.Marshal]::SecureStringToBSTR($s))
$m = [regex]::Match($raw, '(AQ\.[A-Za-z0-9_\-]{20,}|AIza[0-9A-Za-z_\-]{30,})')
if (-not $m.Success) { Write-Host "붙여 넣은 글($($raw.Length)자) 안에 Gemini 키가 없어요. AI Studio에서 키 옆 복사 버튼을 누른 뒤 다시 실행해 주세요."; exit 1 }
$k = $m.Value
try {
  Invoke-RestMethod -Uri 'https://generativelanguage.googleapis.com/v1beta/models?pageSize=1' -Headers @{ 'x-goog-api-key' = $k } -TimeoutSec 20 | Out-Null
} catch { Write-Host "Google이 이 키를 거부했어요: $($_.Exception.Message)"; exit 1 }
[Environment]::SetEnvironmentVariable('GEMINI_API_KEY', $k, 'User')
$dir = Join-Path $HOME '.gemini'; New-Item -ItemType Directory -Force -Path $dir | Out-Null
$f = Join-Path $dir 'settings.json'
$cfg = if (Test-Path $f) { Get-Content $f -Raw | ConvertFrom-Json } else { New-Object psobject }
if (-not $cfg.PSObject.Properties['security']) { $cfg | Add-Member security (New-Object psobject) }
if (-not $cfg.security.PSObject.Properties['auth']) { $cfg.security | Add-Member auth (New-Object psobject) }
$cfg.security.auth | Add-Member selectedType 'gemini-api-key' -Force
[IO.File]::WriteAllText($f, ($cfg | ConvertTo-Json -Depth 10), (New-Object System.Text.UTF8Encoding $false))
Write-Host "성공: 키를 확인하고 저장했어요 ($($k.Length)자)."
