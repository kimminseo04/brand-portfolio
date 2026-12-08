param()

$ErrorActionPreference = 'Stop'
$required = @('git', 'gh', 'python', 'claude', 'codex')
$missing = @($required | Where-Object { -not (Get-Command $_ -ErrorAction SilentlyContinue) })
$billingVariables = @(
    'OPENAI_API_KEY',
    'ANTHROPIC_API_KEY',
    'ANTHROPIC_AUTH_TOKEN',
    'ANTHROPIC_BASE_URL',
    'OPENAI_BASE_URL',
    'CLAUDE_CODE_USE_BEDROCK',
    'CLAUDE_CODE_USE_VERTEX',
    'CLAUDE_CODE_USE_FOUNDRY'
)
$setVariables = @($billingVariables | Where-Object {
    -not [string]::IsNullOrWhiteSpace([Environment]::GetEnvironmentVariable($_, 'Process'))
})

if ($missing.Count -gt 0) {
    Write-Host ('필수 명령 없음: ' + ($missing -join ', '))
}
if ($setVariables.Count -gt 0) {
    Write-Host ('종량제 연결 가능 환경 변수 감지: ' + ($setVariables -join ', '))
}
if ($missing.Count -gt 0 -or $setVariables.Count -gt 0) {
    Write-Host '협업 실행기를 시작하지 마세요. 구독 로그인 및 설정을 확인하세요.'
    exit 1
}

Write-Host '기본 환경 점검 통과. 이 점검만으로 구독 요금제가 보장되지는 않습니다.'
Write-Host 'Claude /status, Codex 로그인, GitHub 인증, 계정별 추가 사용량 결제 차단을 직접 확인하세요.'
exit 0

