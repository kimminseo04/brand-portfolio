<#
  assemble-30s.ps1 - 30-second promo assembler shared by the three brands (ffmpeg / ffprobe only).

  Reads tools/video/<brand>_30s.json (segments, captions, end card) and builds
    exports/video/final/<brand>_30s_16x9.mp4        when all Veo clips exist in exports/video/clips/<brand>/
    exports/video/final/<brand>_30s_16x9_temp.mp4   when any clip is missing (that segment is the matching
                                                     assets/<brand>/ photo, marked TEMP in the corner)
  Output: exactly 30.0 s, 1920x1080, 30 fps, H.264 (yuv420p) + a silent AAC track (music is added later
  from docs/video/<brand>_30s_cue.md). Veo's own audio is dropped.
  Then writes exports/video/review/<brand>_30s_sheet.png (30 frames, one per second, 6x5 tiles).

  Usage (from anywhere):
    powershell -ExecutionPolicy Bypass -File tools/video/assemble-30s.ps1 -Brand muon
    ... -Brand muon -Placeholder      # force the photo version even if clips exist
#>
param(
  [string]$Brand = 'muon',
  [switch]$Placeholder,
  [string]$Ffmpeg = 'ffmpeg',
  [string]$Ffprobe = 'ffprobe'
)
$ErrorActionPreference = 'Stop'
$Root = (Resolve-Path (Join-Path $PSScriptRoot '..\..')).Path
Set-Location $Root
$inv = [Globalization.CultureInfo]::InvariantCulture
function N([double]$x) { $x.ToString('0.###', $inv) }
$utf8 = New-Object System.Text.UTF8Encoding($false)
function Write-Utf8([string]$path, [string]$text) { [IO.File]::WriteAllText((Join-Path $Root $path), $text, $utf8) }
function Invoke-FF([string[]]$ffArgs) {
  & $Ffmpeg -hide_banner -loglevel error -y @ffArgs
  if ($LASTEXITCODE -ne 0) { throw "ffmpeg failed: $($ffArgs -join ' ')" }
}

$cfgPath = "tools/video/${Brand}_30s.json"
if (-not (Test-Path $cfgPath)) { throw "missing $cfgPath" }
$cfg = [IO.File]::ReadAllText((Join-Path $Root $cfgPath), $utf8) | ConvertFrom-Json
$fps = 30; $W = 1920; $H = 1080; $total = 30.0

$tmp = "exports/video/tmp/$Brand"
New-Item -ItemType Directory -Force $tmp, 'exports/video/final', 'exports/video/review', "exports/video/clips/$Brand" | Out-Null
# fonts (Windows 11 ships both). The drive-letter colon is escaped for the filtergraph.
# serif = EN lines and the Korean-only line; sans = Korean translations and labels (Malgun Gothic Regular reads
# better over footage than the variable Noto Sans KR, whose default instance renders thin in ffmpeg).
$Font = @{ serif = "'C\:/Windows/Fonts/NotoSerifKR-VF.ttf'"; sans = "'C\:/Windows/Fonts/malgun.ttf'" }
foreach ($fontName in 'NotoSerifKR-VF.ttf', 'malgun.ttf') { if (-not (Test-Path "C:/Windows/Fonts/$fontName")) { throw "font C:/Windows/Fonts/$fontName not found" } }

# ---- 1. segments --------------------------------------------------------------------------------
$sum = 0.0; foreach ($s in $cfg.segments) { $sum += [double]$s.dur }; $sum += [double]$cfg.endCard.dur
if ([math]::Abs($sum - $total) -gt 0.001) { throw "segments + end card = $sum s, expected $total s" }

$list = @(); $usedPhoto = $false; $i = 0
foreach ($s in $cfg.segments) {
  $i++
  $frames = [int][math]::Round([double]$s.dur * $fps)
  $clip = "exports/video/clips/$Brand/$($s.clip)"
  $fade = ''
  if ($s.fadeIn) { $fade += ",fade=t=in:st=0:d=$(N $s.fadeIn)" }
  if ($s.fadeOutToColor) { $fade += ",fade=t=out:st=$(N ([double]$s.dur - [double]$s.fadeOutToColor)):d=$(N $s.fadeOutToColor):color=$($cfg.fadeColor)" }
  $out = "$tmp/seg$i.mp4"
  if ((Test-Path $clip) -and -not $Placeholder) {
    Write-Host "seg$i  clip  $clip  in=$($s.clipIn)s  dur=$($s.dur)s"
    $vf = "fps=$fps,scale=${W}:${H}:force_original_aspect_ratio=increase,crop=${W}:${H},setsar=1,format=yuv420p$fade"
    Invoke-FF @('-ss', (N $s.clipIn), '-i', $clip, '-an', '-vf', $vf, '-frames:v', "$frames", '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', $out)
  } else {
    $usedPhoto = $true
    Write-Host "seg$i  PHOTO $($s.photo)  dur=$($s.dur)s  (no $clip)"
    Write-Utf8 "$tmp/tag$i.txt" "TEMP  clip$i  ·  $(Split-Path $s.photo -Leaf)"
    $vf = "scale=${W}:-2,crop=${W}:${H}:0:(ih-${H})*$(N $s.cropY),setsar=1,format=yuv420p$fade," +
          "drawtext=fontfile=$($Font.sans):textfile=$tmp/tag$i.txt:expansion=none:fontsize=18:fontcolor=white@0.75:" +
          "shadowcolor=black@0.5:shadowy=1:x=w-tw-40:y=36"
    Invoke-FF @('-loop', '1', '-framerate', "$fps", '-i', $s.photo, '-vf', $vf, '-frames:v', "$frames", '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p', $out)
  }
  $list += "file 'seg$i.mp4'"
}
$i++
$ec = $cfg.endCard
if (-not (Test-Path $ec.png)) { throw "missing end card $($ec.png)" }
Write-Host "seg$i  END   $($ec.png)  dur=$($ec.dur)s"
$vf = "scale=${W}:${H},setsar=1,format=yuv420p,fade=t=in:st=0:d=$(N $ec.fadeIn):color=$($cfg.fadeColor)"
Invoke-FF @('-loop', '1', '-framerate', "$fps", '-i', $ec.png, '-vf', $vf, '-frames:v', "$([int][math]::Round([double]$ec.dur * $fps))", '-c:v', 'libx264', '-crf', '14', '-preset', 'medium', '-pix_fmt', 'yuv420p', "$tmp/seg$i.mp4")
$list += "file 'seg$i.mp4'"
Write-Utf8 "$tmp/list.txt" (($list -join "`n") + "`n")
Invoke-FF @('-f', 'concat', '-safe', '0', '-i', "$tmp/list.txt", '-c', 'copy', "$tmp/joined.mp4")

# ---- 2. caption gradient + captions ------------------------------------------------------------
$g = $cfg.gradient
Invoke-FF @('-f', 'lavfi', '-i', "color=c=black:s=${W}x$($g.height)", '-vf',
  "format=rgba,geq=r=0:g=0:b=0:a='255*$(N $g.maxAlpha)*pow(Y/H,1.6)'", '-frames:v', '1', "$tmp/grad.png")

$F = 0.4  # caption fade
$fx = New-Object System.Collections.Generic.List[string]
$fx.Add("[0:v][2:v]overlay=0:H-h:enable='between(t,$(N $g.start),$(N $g.end))'[v0]")
$last = 'v0'; $k = 0
function Add-Text([string]$file, [string]$face,[int]$size, [string]$color, [int]$yFromBottom, [double]$s, [double]$e) {
  $script:k++
  $alpha = "if(lt(t,$(N ($s+$F))),(t-$(N $s))/$F,if(gt(t,$(N ($e-$F))),($(N $e)-t)/$F,1))"
  $script:fx.Add("[$script:last]drawtext=fontfile=$($script:Font[$face]):textfile=$file:expansion=none:fontsize=${size}:fontcolor=${color}:" +
    "shadowcolor=black@0.5:shadowx=0:shadowy=2:x=96:y=h-$yFromBottom:alpha='$alpha':enable='between(t,$(N $s),$(N $e))'[t$script:k]")
  $script:last = "t$script:k"
}
$c = 0
foreach ($cap in $cfg.captions) {
  $c++; $s = [double]$cap.start; $e = [double]$cap.end
  if ($cap.en) {
    if ($cap.label) { Write-Utf8 "$tmp/c${c}_l.txt" $cap.label; Add-Text "$tmp/c${c}_l.txt" 'sans' 20 '0xEBD3BC' 236 $s $e }
    Write-Utf8 "$tmp/c${c}_e.txt" $cap.en; Add-Text "$tmp/c${c}_e.txt" 'serif' 42 '0xFBF7F0' 196 $s $e
    if ($cap.ko) { Write-Utf8 "$tmp/c${c}_k.txt" $cap.ko; Add-Text "$tmp/c${c}_k.txt" 'sans' 26 '0xFBF7F0' 126 $s $e }
  } elseif ($cap.ko) {
    Write-Utf8 "$tmp/c${c}_k.txt" $cap.ko; Add-Text "$tmp/c${c}_k.txt" 'serif' 40 '0xFBF7F0' 150 $s $e
  }
}
$fx.Add("[$last]scale=out_range=tv,format=yuv420p[vout]")  # photos decode full-range; deliver limited (TV) range
Write-Utf8 "$tmp/captions.ffgraph" ($fx -join ";`n")

$name = if ($usedPhoto) { "${Brand}_30s_16x9_temp.mp4" } else { "${Brand}_30s_16x9.mp4" }
$final = "exports/video/final/$name"
Invoke-FF @('-i', "$tmp/joined.mp4", '-f', 'lavfi', '-i', 'anullsrc=channel_layout=stereo:sample_rate=48000',
  '-loop', '1', '-i', "$tmp/grad.png", '-/filter_complex', "$tmp/captions.ffgraph",
  '-map', '[vout]', '-map', '1:a', '-r', "$fps", '-frames:v', "$([int]($total * $fps))", '-t', (N $total),
  '-c:v', 'libx264', '-profile:v', 'high', '-crf', '16', '-preset', 'slow', '-pix_fmt', 'yuv420p', '-color_range', 'tv',
  '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', $final)

# ---- 3. check + contact sheet ------------------------------------------------------------------
$dur = & $Ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 $final
$vs = & $Ffprobe -v error -select_streams v:0 -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames -of csv=p=0 $final
Write-Host "output  $final"
Write-Host "ffprobe duration=$dur  video=$vs"
if ([math]::Abs([double]::Parse($dur, $inv) - $total) -gt 0.1) { throw "duration $dur is not $total +/- 0.1 s" }

$sheet = "exports/video/review/${Brand}_30s_sheet.png"
Invoke-FF @('-ss', '0.5', '-i', $final, '-vf',
  "fps=1,scale=480:270,drawtext=fontfile=$($Font.sans):text='%{eif\:n\:d}.5s':fontsize=20:fontcolor=white:box=1:boxcolor=black@0.55:boxborderw=6:x=8:y=8,tile=6x5:margin=8:padding=8:color=0x1E1B18",
  '-frames:v', '1', '-update', '1', $sheet)
Write-Host "sheet   $sheet"
if ($usedPhoto) { Write-Host "NOTE: photo placeholders were used (TEMP). Put clip1..4.mp4 in exports/video/clips/$Brand/ and run again." }
