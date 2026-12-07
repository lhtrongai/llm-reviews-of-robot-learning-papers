# Runs the GPT queue unattended, in order, with rate-limit waits.
# Default: arms A and B for main1..main20 (paper by paper). Use -Arms C for the no-skill arm afterwards.
param([string[]]$Arms = @('A','B'), [int]$PrimaryStopPct = 90, [int]$WeeklyStopPct = 95)
$ErrorActionPreference = 'Stop'
$utf8 = New-Object System.Text.UTF8Encoding($false)
$h = $PSScriptRoot; $root = Split-Path -Parent $h
$runsRoot = Join-Path $root '_runs'; New-Item -ItemType Directory -Force -Path $runsRoot | Out-Null
$status = Join-Path $runsRoot 'queue_status.txt'
function Say($m) { $line = "$(Get-Date -Format 'yyyy-MM-dd HH:mm:ss') $m"; Write-Host $line; [IO.File]::AppendAllText($status, $line + "`r`n", $utf8) }
# keep the PC awake while the queue runs
Add-Type -Namespace W -Name P -MemberDefinition '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint f);'
[void][W.P]::SetThreadExecutionState([uint32]2147483649)  # ES_CONTINUOUS | ES_SYSTEM_REQUIRED
function LastRate {
  $m = Get-ChildItem -Recurse -File -Filter meta.json $root -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending
  foreach ($f in $m) { try { $j = Get-Content $f.FullName -Raw | ConvertFrom-Json; if ($j.rate_limits_at_end) { return $j.rate_limits_at_end } } catch {} }
  return $null
}
function WaitIfNeeded {
  $r = LastRate; if (-not $r) { return $true }
  if ($r.secondary -and $r.secondary.used_percent -ge $WeeklyStopPct) {
    $t = [DateTimeOffset]::FromUnixTimeSeconds([int64]$r.secondary.resets_at).LocalDateTime
    Say "weekly limit at $($r.secondary.used_percent)% - stop. Weekly window resets $t. Double-click run_all.bat again after that."; return $false }
  if ($r.primary -and $r.primary.used_percent -ge $PrimaryStopPct) {
    $t = [DateTimeOffset]::FromUnixTimeSeconds([int64]$r.primary.resets_at).LocalDateTime.AddMinutes(2)
    if ($t -gt (Get-Date)) { Say "5-hour limit at $($r.primary.used_percent)% - waiting until $t"; Start-Sleep -Seconds ([int](($t - (Get-Date)).TotalSeconds)) } }
  return $true
}
$queue = @(); foreach ($i in 1..20) { foreach ($a in $Arms) { $queue += ,@("main$i", $a) } }
Say "queue start: arms $($Arms -join ',') ($($queue.Count) runs, done ones skipped)"
foreach ($q in $queue) {
  $paper = $q[0]; $arm = $q[1]; $tag = "${paper}_arm$arm"
  if (Test-Path (Join-Path $root "$paper\arm$arm\review.md")) { continue }
  $attempt = 0; $limitRetries = 0
  while ($true) {
    if (-not (WaitIfNeeded)) { exit 2 }
    $attempt++
    Say "$tag attempt $attempt start"
    & powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $h 'run_one.ps1') -Paper $paper -Arm $arm
    $code = $LASTEXITCODE
    if ($code -eq 0) { Say "$tag ok"; break }
    if ($code -eq 4 -and $limitRetries -lt 3) {
      $limitRetries++; $attempt--
      Say "$tag hit usage limit - waiting 30 min, then rerun from scratch"; Start-Sleep -Seconds 1800; continue }
    if ($attempt -ge 2) { Say "$tag FAILED twice (exit $code) - queue stopped. Tell Claude."; exit 1 }
    Say "$tag failed (exit $code) - rerun from scratch"
  }
}
Say 'queue done'
