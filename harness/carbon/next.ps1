# Carbon runs in Antigravity: one run per double-click of next.bat.
# Order: main1 A, main1 B, ..., main5 B. Saves the answer from the clipboard into <paper>\arm<X>\response.md.
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$utf8 = New-Object System.Text.UTF8Encoding($false)
$order = @()
foreach ($p in 1..5) { foreach ($a in 'A','B') { $order += ,@("main$p", $a) } }
$next = $null
foreach ($r in $order) {
  $f = Join-Path $root ("{0}\arm{1}\response.md" -f $r[0], $r[1])
  if (-not (Test-Path $f) -or (Get-Item $f).Length -lt 200) { $next = $r; break }
}
if (-not $next) { Write-Host 'Da xong ca 10 luot.'; exit 0 }
$paper = $next[0]; $arm = $next[1]; $tag = "${paper}_arm$arm"
$runDir = Join-Path $root "$paper\arm$arm"
New-Item -ItemType Directory -Force -Path $runDir | Out-Null
$promptFile = Join-Path $root "$paper\arm$arm.prompt.md"
$prompt = [IO.File]::ReadAllText($promptFile)
Set-Clipboard -Value $prompt
$started = Get-Date
Write-Host ""
Write-Host "LUOT: $tag"
Write-Host "Prompt da chep vao clipboard ($promptFile)."
Write-Host "1. App Antigravity desktop, This Computer, No Project, chat moi, quyen Default, Gemini 4 Carbon, thinking High."
Write-Host "2. Dan prompt (Ctrl+V). Khong gan file; prompt da co duong dan tuyet doi."
Write-Host "3. Chi cho phep doc 2 file do (allow this time); tu choi ghi file va lenh khac."
Write-Host "4. Khi Carbon tra loi xong: bam Copy duoi cau tra loi, roi quay lai day bam Enter."
Write-Host "   Neu luot bi cat ngang hay loi: go R roi Enter de bo luot nay (chay lai tu dau)."
$ans = Read-Host "Enter khi da Copy"
$ended = Get-Date
$meta = [ordered]@{ run = $tag; platform = 'Antigravity desktop, This Computer, No Project, permissions Default'; model = 'Gemini 4 Carbon'; thinking = 'High'; skill_file = "skill_arm${arm}_merged.md"; prompt_file = "$paper\arm$arm.prompt.md"; prompt_copied = $started.ToString('s'); answer_copied = $ended.ToString('s'); wall_min = [math]::Round(($ended - $started).TotalMinutes, 1) }
if ($ans -match '^[Rr]') {
  $meta.status = 'aborted_by_user'
  [IO.File]::AppendAllText((Join-Path $PSScriptRoot 'log.tsv'), "$tag`t$($meta.prompt_copied)`t$($meta.answer_copied)`t$($meta.wall_min)`taborted`r`n", $utf8)
  Write-Host 'Da ghi luot bi bo. Bam dup next.bat de chay lai tu dau trong chat moi.'; exit 1
}
$text = Get-Clipboard -Raw
if (-not $text -or $text.Trim() -eq $prompt.Trim() -or $text.Length -lt 500) {
  Write-Host 'Clipboard chua co cau tra loi (trong, qua ngan, hoac van la prompt). Copy lai roi bam dup next.bat; luot nay chua luu.'; exit 2
}
[IO.File]::WriteAllText((Join-Path $runDir 'response.md'), $text, $utf8)
$meta.status = 'saved'; $meta.response_chars = $text.Length
[IO.File]::WriteAllText((Join-Path $runDir 'meta.json'), ($meta | ConvertTo-Json), $utf8)
$logTsv = Join-Path $PSScriptRoot 'log.tsv'
if (-not (Test-Path $logTsv)) { [IO.File]::WriteAllText($logTsv, "run`tprompt_copied`tanswer_copied`twall_min`tstatus`r`n", $utf8) }
[IO.File]::AppendAllText($logTsv, "$tag`t$($meta.prompt_copied)`t$($meta.answer_copied)`t$($meta.wall_min)`tsaved`r`n", $utf8)
Write-Host "Da luu $tag ($($text.Length) ky tu, $($meta.wall_min) phut). Bao Claude kiem muc LOG."
