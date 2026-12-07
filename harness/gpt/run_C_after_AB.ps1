# Waits until the running A,B queue writes 'queue done', then starts arm C in this window.
$status = Join-Path (Split-Path $PSScriptRoot -Parent) '_runs\queue_status.txt'
Write-Host "Waiting for the A,B queue to finish (checks every 2 min)..."
while ($true) {
  $last = Get-Content $status -Tail 1
  if ($last -match 'queue done') { break }
  if ($last -match 'queue stopped') { Write-Host "A,B queue stopped with an error - not starting C."; exit 1 }
  Start-Sleep -Seconds 120
}
Write-Host "A,B queue done - starting arm C."
& (Join-Path $PSScriptRoot 'run_all.ps1') -Arms C
