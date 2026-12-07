# One GPT run of the ICLR 2027 study: Codex CLI, clean CODEX_HOME, prompt from file via stdin.
param([Parameter(Mandatory=$true)][string]$Paper, [Parameter(Mandatory=$true)][ValidateSet('A','B','C')][string]$Arm)
$ErrorActionPreference = 'Stop'
$utf8 = New-Object System.Text.UTF8Encoding($false)
$h = $PSScriptRoot
$root = Split-Path -Parent $h
$tag = "${Paper}_arm$Arm"
$ws = Join-Path $root "$Paper\arm$Arm"
$promptFile = Join-Path $root "$Paper\arm$Arm.prompt.md"
$codexHome = Join-Path $h 'codex_home'
$model = 'gpt-6.2-sol'; $effort = 'max'
$runsRoot = Join-Path $root '_runs'
New-Item -ItemType Directory -Force -Path $runsRoot | Out-Null

# workspace must be clean: paper.txt (+ skill for A and B), nothing else
$expected = @('paper.txt'); if ($Arm -ne 'C') { $expected += 'skill' }
$have = @(Get-ChildItem -Force $ws | ForEach-Object Name)
$extra = @($have | Where-Object { $expected -notcontains $_ })
if ($extra.Count -gt 0) { Write-Host "[$tag] workspace not clean: $($extra -join ', ') - stop."; exit 3 }

$codex = (Get-Command codex -ErrorAction SilentlyContinue).Source
if (-not $codex -and (Test-Path "$env:LOCALAPPDATA\Programs\OpenAI\Codex\bin\codex.exe")) { $codex = "$env:LOCALAPPDATA\Programs\OpenAI\Codex\bin\codex.exe" }
if (-not $codex) { Write-Host "[$tag] codex not found - stop."; exit 5 }
$env:CODEX_HOME = $codexHome
$ver = (& $codex --version 2>&1 | Out-String).Trim()

$stamp = Get-Date -Format 'yyyyMMdd_HHmmss'
$runDir = Join-Path $runsRoot "${tag}_$stamp"
New-Item -ItemType Directory -Force -Path $runDir | Out-Null
$events = Join-Path $runDir 'events.jsonl'; $errf = Join-Path $runDir 'stderr.txt'; $last = Join-Path $runDir 'last_message.txt'
$args1 = "exec --json --skip-git-repo-check -c web_search=`"live`" -m $model -c model_reasoning_effort=`"$effort`" -s workspace-write -C `"$ws`" -o `"$last`" -"
$cmdFile = Join-Path $runDir 'run.cmd'
[IO.File]::WriteAllText($cmdFile, "@echo off`r`nset `"CODEX_HOME=$codexHome`"`r`ncd /d `"$ws`"`r`n`"$codex`" $args1 < `"$promptFile`" > `"$events`" 2> `"$errf`"`r`n", (New-Object System.Text.ASCIIEncoding))
Copy-Item (Join-Path $codexHome 'config.toml') (Join-Path $runDir 'config_used.toml')

$started = Get-Date
Write-Host "[$tag] start $($started.ToString('HH:mm:ss')) - $ver, $model, effort $effort. Keep this window open."
$p = Start-Process -FilePath 'cmd.exe' -ArgumentList '/c', "`"$cmdFile`"" -NoNewWindow -Wait -PassThru
$ended = Get-Date
$exitCode = $p.ExitCode

# parse events: usage, errors, web search items (no review text is read here)
$inTok = 0; $cachedTok = 0; $outTok = 0; $reasonTok = 0; $nWeb = 0; $errors = @(); $webItems = @(); $cmds = @(); $threadId = $null
if (Test-Path $events) {
  foreach ($line in [IO.File]::ReadAllLines($events)) {
    if (-not $line.Trim().StartsWith('{')) { continue }
    try { $e = $line | ConvertFrom-Json } catch { continue }
    if ($e.type -eq 'thread.started') { $threadId = $e.thread_id }
    if ($e.type -eq 'turn.completed' -and $e.usage) {
      $inTok += [int64]$e.usage.input_tokens; $cachedTok += [int64]$e.usage.cached_input_tokens; $outTok += [int64]$e.usage.output_tokens
      if ($e.usage.reasoning_output_tokens) { $reasonTok += [int64]$e.usage.reasoning_output_tokens }
    }
    if ($e.type -in @('turn.failed','error')) { $errors += ($line.Substring(0, [Math]::Min(600, $line.Length))) }
    if ($e.type -eq 'item.completed' -and $e.item -and ("$($e.item.type)" -match 'web_search')) { $nWeb++; $webItems += ($e.item | ConvertTo-Json -Compress -Depth 6) }
    if ($e.type -eq 'item.completed' -and $e.item -and ("$($e.item.type)" -eq 'command_execution')) { $cmds += ("[exit " + $e.item.exit_code + "] " + $e.item.command) }
  }
}
[IO.File]::WriteAllLines((Join-Path $runDir 'web_items.jsonl'), [string[]]$webItems, $utf8)
[IO.File]::WriteAllLines((Join-Path $runDir 'commands.txt'), [string[]]$cmds, $utf8)

# rate limits from the session file (token_count lines only)
$rate = $null
$sess = Get-ChildItem -Recurse -File (Join-Path $codexHome 'sessions') -ErrorAction SilentlyContinue | Where-Object { $threadId -and $_.Name -like "*$threadId*" } | Select-Object -First 1
if ($sess) {
  foreach ($line in [IO.File]::ReadAllLines($sess.FullName)) {
    if ($line -match '"rate_limits"') { try { $j = $line | ConvertFrom-Json; if ($j.payload.rate_limits) { $rate = $j.payload.rate_limits } } catch {} }
  }
}

$reviewPath = Join-Path $ws 'review.md'; $logPath = Join-Path $ws 'log.json'
$meta = [ordered]@{
  run = $tag; channel = 'ChatGPT subscription (Codex CLI, ChatGPT login)'; harness = 'Codex CLI exec, Windows, clean CODEX_HOME'; codex_version = $ver
  model = $model; effort = $effort; web_search = 'live'; skill = $(if ($Arm -eq 'A') { '3b6196d' } elseif ($Arm -eq 'B') { 'e06dca9' } else { 'none' })
  started = $started.ToString('s'); ended = $ended.ToString('s'); duration_min = [math]::Round(($ended - $started).TotalMinutes, 1)
  exit_code = $exitCode; thread_id = $threadId
  input_tokens = $inTok; cached_input_tokens = $cachedTok; output_tokens = $outTok; reasoning_output_tokens = $reasonTok
  web_search_items = $nWeb; rate_limits_at_end = $rate; errors = $errors
  review_exists = (Test-Path $reviewPath); review_bytes = $(if (Test-Path $reviewPath) { (Get-Item $reviewPath).Length } else { 0 }); log_exists = (Test-Path $logPath)
}
$ok = ($exitCode -eq 0) -and $meta.review_exists -and $meta.log_exists -and ($errors.Count -eq 0)
$meta.status = $(if ($ok) { 'ok' } else { 'failed' })
$hitLimit = (($errors -join ' ') -match 'usage limit|rate limit|quota|429')
$meta.hit_usage_limit = $hitLimit
if (-not $ok) {
  $left = @(Get-ChildItem -Force $ws | Where-Object { $expected -notcontains $_.Name })
  if ($left.Count -gt 0) { $lo = Join-Path $runDir 'workspace_leftovers'; New-Item -ItemType Directory -Force -Path $lo | Out-Null; foreach ($f in $left) { Move-Item -Path $f.FullName -Destination $lo }; $meta.leftovers_moved = @($left | ForEach-Object Name) }
} else {
  $extraOut = @(Get-ChildItem -Force $ws | Where-Object { @('paper.txt','skill','review.md','log.json') -notcontains $_.Name } | ForEach-Object Name)
  $meta.other_files_in_workspace = $extraOut
}
[IO.File]::WriteAllText((Join-Path $runDir 'meta.json'), ($meta | ConvertTo-Json -Depth 8), $utf8)
$finalDir = $runDir
if ($ok) { $finalDir = Join-Path $ws 'harness'; Move-Item -Path $runDir -Destination $finalDir }
$usageTsv = Join-Path $runsRoot 'usage.tsv'
if (-not (Test-Path $usageTsv)) { [IO.File]::WriteAllText($usageTsv, "run`tstarted`tduration_min`tinput_tokens`tcached_input`toutput_tokens`tweb_items`tstatus`thit_limit`tfolder`r`n", $utf8) }
[IO.File]::AppendAllText($usageTsv, "$tag`t$($meta.started)`t$($meta.duration_min)`t$inTok`t$cachedTok`t$outTok`t$nWeb`t$($meta.status)`t$hitLimit`t$finalDir`r`n", $utf8)
Write-Host "[$tag] $($meta.status) - $($meta.duration_min) min, in $inTok (cached $cachedTok), out $outTok tokens, web items $nWeb. Log: $finalDir"
if ($ok) { exit 0 } elseif ($hitLimit) { exit 4 } else { exit 1 }
