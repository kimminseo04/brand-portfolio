<#
  assemble-30s.ps1 — 30초 홍보 영상 편집 (세 브랜드 공용, ffmpeg만 사용)
  인코딩: BOM 포함 UTF-8 로 저장할 것 (Windows PowerShell 5.1 은 BOM 없는 UTF-8 한글을 ANSI 로 읽어 구문 오류가 난다)

  설정: tools/video/<brand>_30s.json  (클립 구간, 자막, 임시 사진, 엔드 카드, 출력 경로)
  입력: <clipsDir>/clip1.mp4 … clipN.mp4  (Veo 8초 클립)
  출력: 클립이 모두 있으면 final, 하나라도 없으면 그 구간을 사진(느린 줌/팬)으로 채운 draft
        + 콘택트 시트(0.5초, 1.5초 … 29.5초 프레임 30장, 6×5 타일)

  사용:
    powershell -ExecutionPolicy Bypass -File tools/video/assemble-30s.ps1 -Brand ranok
    powershell -ExecutionPolicy Bypass -File tools/video/assemble-30s.ps1 -Brand ranok -Draft   # 클립 무시, 사진 임시판
#>
param(
  [Parameter(Mandatory = $true)][string]$Brand,
  [switch]$Draft,
  [string]$FontFile = ''
)
$ErrorActionPreference = 'Stop'
$Inv = [Globalization.CultureInfo]::InvariantCulture
function F([double]$x) { $x.ToString('0.###', $Inv) }
$Utf8 = New-Object Text.UTF8Encoding $false

$Root = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
function P([string]$rel) { Join-Path $Root $rel }

$cfgPath = Join-Path $PSScriptRoot "$($Brand)_30s.json"
if (-not (Test-Path $cfgPath)) { throw "설정 파일이 없습니다: $cfgPath" }
$cfg = (Get-Content $cfgPath -Raw -Encoding UTF8) | ConvertFrom-Json

$ffmpeg = (Get-Command ffmpeg -ErrorAction Stop).Source
$ffprobe = (Get-Command ffprobe -ErrorAction Stop).Source

# 작업 폴더 (자막 텍스트·글꼴·필터 스크립트). 글꼴은 상대 경로로 써서 Windows 드라이브 콜론 이스케이프를 피한다.
$work = Join-Path $env:TEMP "assemble30s_$Brand"
if (Test-Path $work) { Remove-Item $work -Recurse -Force }
New-Item -ItemType Directory -Path $work | Out-Null
if (-not $FontFile) {
  foreach ($c in @("$env:WINDIR\Fonts\NotoSerifKR-VF.ttf", "$env:WINDIR\Fonts\malgun.ttf")) { if (Test-Path $c) { $FontFile = $c; break } }
}
if (-not (Test-Path $FontFile)) { throw "한글 글꼴을 찾을 수 없습니다. -FontFile 로 지정하세요." }
Copy-Item $FontFile (Join-Path $work 'font.ttf')

$FPS = 30; $W = 1920; $H = 1080
$fg = $cfg.style.fg; $ac = $cfg.style.accent
$txtN = 0
function TextFile([string]$s) {
  $script:txtN++; $name = "t$($script:txtN).txt"
  [IO.File]::WriteAllText((Join-Path $work $name), $s, $Utf8); return $name
}
function Alpha([double]$a, [double]$b) {
  $a1 = F ($a + 0.6); $b0 = F ($b - 0.6); $a = F $a; $b = F $b
  "if(lt(t,$a),0,if(lt(t,$a1),(t-$a)/0.6,if(lt(t,$b0),1,if(lt(t,$b),($b-t)/0.6,0))))"
}
function DrawText([string]$file, [int]$size, [string]$color, [string]$y, [double]$a, [double]$b) {
  "drawtext=fontfile=font.ttf:textfile=$($file):expansion=none:fontsize=$($size):fontcolor=0x$($color):x=(w-text_w)/2:y=$($y):shadowcolor=black@0.55:shadowx=0:shadowy=2:alpha='$(Alpha $a $b)':enable='between(t,$(F $a),$(F $b))'"
}

$inputs = New-Object Collections.Generic.List[string]
$graph = New-Object Collections.Generic.List[string]
$nIn = 0; $usedClips = 0; $hasClipAudio = $false
$segCount = $cfg.segments.Count
$total = 0.0

for ($i = 0; $i -lt $segCount; $i++) {
  $s = $cfg.segments[$i]; $dur = [double]$s.dur; $N = [int][math]::Round($dur * $FPS); $total += $dur
  $clipPath = P (Join-Path $cfg.clipsDir $s.clip)
  $useClip = (-not $Draft) -and (Test-Path $clipPath)
  $post = "setsar=1,format=yuv420p"
  if ([double]$s.fadeIn -gt 0) { $post += ",fade=t=in:st=0:d=$(F $s.fadeIn)" }
  if ([double]$s.fadeOut -gt 0) { $post += ",fade=t=out:st=$(F ($dur - [double]$s.fadeOut)):d=$(F $s.fadeOut)" }
  # 자막 가독성: 화면 아래 360px을 12단계로 살짝 어둡게 (밝은 하늘·물·침구 위 자막용)
  for ($g = 0; $g -lt 12; $g++) { $post += ",drawbox=x=0:y=ih-$(360 - 30 * $g):w=iw:h=30:color=black@$((0.035 * ($g + 1)).ToString('0.000', $Inv)):t=fill" }
  foreach ($l in $s.labels) { $post += "," + (DrawText (TextFile $l.text) 26 $ac 'h-236' $l.start $l.end) }
  if ($s.en) { $post += "," + (DrawText (TextFile $s.en) 56 $fg 'h-196' $s.capStart $s.capEnd) }
  if ($s.ko) { $post += "," + (DrawText (TextFile $s.ko) 32 $fg 'h-122' $s.capStart $s.capEnd) }

  if ($useClip) {
    $usedClips++
    $inputs.AddRange([string[]]@('-ss', (F $s.in), '-t', (F ($dur + 0.5)), '-i', $clipPath)); $k = $nIn; $nIn++
    $graph.Add("[$($k):v]fps=$FPS,scale=$($W):$($H):force_original_aspect_ratio=increase,crop=$($W):$($H),tpad=stop_mode=clone:stop_duration=$(F $dur),trim=duration=$(F $dur),setpts=PTS-STARTPTS,$post[v$i]")
    $aStreams = & $ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 $clipPath
    if ($aStreams) {
      $hasClipAudio = $true
      $graph.Add("[$($k):a]aresample=48000,aformat=channel_layouts=stereo,apad,atrim=duration=$(F $dur),asetpts=PTS-STARTPTS,afade=t=in:d=0.15,afade=t=out:st=$(F ($dur - 0.15)):d=0.15[a$i]")
    } else {
      $graph.Add("aevalsrc=0|0:c=stereo:s=48000:d=$(F $dur)[a$i]")
    }
  } else {
    if (-not (Test-Path (P $s.photo))) { throw "임시 사진이 없습니다: $($s.photo)" }
    $pre = "scale=3840:2160:force_original_aspect_ratio=increase,crop=3840:2160"
    function ZP([string]$move, [int]$frames) {
      $d = $frames - 1
      switch ($move) {
        'pan'   { "zoompan=z='1.12':x='(iw-iw/zoom)*on/$d':y='(ih-ih/zoom)/2':d=$($frames):s=$($W)x$($H):fps=$FPS" }
        'still' { "zoompan=z='1.0+0.02*on/$d':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=$($frames):s=$($W)x$($H):fps=$FPS" }
        default { "zoompan=z='1.0+0.07*on/$d':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=$($frames):s=$($W)x$($H):fps=$FPS" }
      }
    }
    $inputs.AddRange([string[]]@('-i', (P $s.photo))); $k = $nIn; $nIn++
    if ($s.photo2) {
      $xa = [double]$s.xfadeAt; $nA = [int][math]::Round(($xa + 1.0) * $FPS); $nB = $N - [int][math]::Round($xa * $FPS)
      $inputs.AddRange([string[]]@('-i', (P $s.photo2))); $k2 = $nIn; $nIn++
      $graph.Add("[$($k):v]$pre,$(ZP $s.move $nA),setsar=1,format=yuv420p[p$($i)a]")
      $graph.Add("[$($k2):v]$pre,$(ZP $s.move $nB),setsar=1,format=yuv420p[p$($i)b]")
      $graph.Add("[p$($i)a][p$($i)b]xfade=transition=fade:duration=1:offset=$(F $xa),trim=duration=$(F $dur),setpts=PTS-STARTPTS,$post[v$i]")
    } else {
      $graph.Add("[$($k):v]$pre,$(ZP $s.move $N),trim=duration=$(F $dur),setpts=PTS-STARTPTS,$post[v$i]")
    }
    $graph.Add("aevalsrc=0|0:c=stereo:s=48000:d=$(F $dur)[a$i]")
  }
}

# 엔드 카드
$ed = [double]$cfg.endDuration; $total += $ed
$inputs.AddRange([string[]]@('-loop', '1', '-framerate', "$FPS", '-t', (F $ed), '-i', (P $cfg.endCard))); $ke = $nIn; $nIn++
$graph.Add("[$($ke):v]scale=$($W):$($H),fps=$FPS,setsar=1,format=yuv420p,trim=duration=$(F $ed),setpts=PTS-STARTPTS,fade=t=in:st=0:d=0.6,fade=t=out:st=$(F ($ed - 0.5)):d=0.5[vend]")
$graph.Add("aevalsrc=0|0:c=stereo:s=48000:d=$(F $ed)[aend]")

$vl = ''; $al = ''
for ($i = 0; $i -lt $segCount; $i++) { $vl += "[v$i]"; $al += "[a$i]" }
$graph.Add("$($vl)[vend]concat=n=$($segCount + 1):v=1:a=0[vout]")
$graph.Add("$($al)[aend]concat=n=$($segCount + 1):v=0:a=1[aclips]")

# 파도 대용 잡음 (저작권 없음). 클립 자연음이 있으면 엔드 카드 직전부터만 이어 준다.
$T = F $total
$inputs.AddRange([string[]]@('-f', 'lavfi', '-t', $T, '-i', 'anoisesrc=color=brown:amplitude=0.6:sample_rate=48000')); $kb = $nIn; $nIn++
$bedIn = if ($hasClipAudio) { "afade=t=in:st=$(F ($total - $ed - 1)):d=1" } else { "afade=t=in:st=0:d=1.5" }
$graph.Add("[$($kb):a]highpass=f=40,lowpass=f=500,volume='0.35+0.3*sin(2*PI*t/7)':eval=frame,aformat=channel_layouts=stereo,volume=$(F $cfg.bedVolume),$bedIn,afade=t=out:st=$(F ($total - 3)):d=3[bed]")
$mixIn = '[aclips][bed]'; $mixN = 2
if ($cfg.music -and (Test-Path (P $cfg.music))) {
  $inputs.AddRange([string[]]@('-i', (P $cfg.music))); $km = $nIn; $nIn++
  $graph.Add("[$($km):a]aresample=48000,aformat=channel_layouts=stereo,atrim=duration=$T,volume=$(F $cfg.musicVolume),afade=t=out:st=$(F ($total - 3)):d=3[mus]")
  $mixIn += '[mus]'; $mixN = 3
}
$graph.Add("$($mixIn)amix=inputs=$($mixN):duration=first:normalize=0,alimiter=limit=0.9[aout]")

$isFinal = (-not $Draft) -and ($usedClips -eq $segCount)
$out = if ($isFinal) { P $cfg.final } else { P $cfg.draft }
New-Item -ItemType Directory -Force -Path (Split-Path $out) | Out-Null
$fcPath = Join-Path $work 'filter.txt'
[IO.File]::WriteAllText($fcPath, ($graph -join ";`n"), $Utf8)

Write-Host "[$Brand] 클립 $usedClips/$segCount 사용 → $(if ($isFinal) {'최종본'} else {'임시판'}): $out"
$totalFrames = [int][math]::Round($total * $FPS)
$ffArgs = @('-hide_banner', '-loglevel', 'warning', '-stats', '-y') + $inputs.ToArray() + @(
  '-/filter_complex', 'filter.txt', '-map', '[vout]', '-map', '[aout]',
  '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-pix_fmt', 'yuv420p', '-r', "$FPS", '-frames:v', "$totalFrames",
  '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', $T, '-movflags', '+faststart', $out)
Push-Location $work
try { & $ffmpeg @ffArgs; if ($LASTEXITCODE -ne 0) { throw "ffmpeg 실패 (코드 $LASTEXITCODE)" } } finally { Pop-Location }

# 확인 (ffprobe)
$dur = & $ffprobe -v error -show_entries format=duration -of csv=p=0 $out
$vinfo = & $ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames -of csv=p=0 $out
Write-Host "길이 $dur 초 · 영상 $vinfo"
if ([math]::Abs([double]::Parse($dur, $Inv) - $total) -gt 0.1) { throw "길이가 $T 초 ±0.1 을 벗어났습니다: $dur" }

# 콘택트 시트: 0.5, 1.5, … 초 프레임 30장, 6×5
$sheet = P $cfg.sheet
New-Item -ItemType Directory -Force -Path (Split-Path $sheet) | Out-Null
$cols = 6; $rows = [int][math]::Ceiling($total / $cols)
$sv = "select='eq(mod(n\,$FPS)\,$([int]($FPS / 2)))',scale=480:270,drawtext=fontfile=font.ttf:text='%{eif\:n\:d}.5s':fontsize=18:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=4:x=6:y=6,tile=$($cols)x$($rows):padding=6:margin=6:color=0x$($cfg.style.sheetBg)"
[IO.File]::WriteAllText((Join-Path $work 'sheet.txt'), $sv, $Utf8)
Push-Location $work
try {
  & $ffmpeg -hide_banner -loglevel warning -y -i $out '-/vf' 'sheet.txt' -frames:v 1 -update 1 $sheet
  if ($LASTEXITCODE -ne 0) { throw "콘택트 시트 실패" }
} finally { Pop-Location }
Write-Host "콘택트 시트: $sheet"
