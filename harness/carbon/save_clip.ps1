param([Parameter(Mandatory=$true)][string]$Run)
$root = '<WORKDIR>\carbon_runs'
$dir = Join-Path $root $Run
if (-not (Test-Path $dir)) { New-Item -ItemType Directory -Path $dir | Out-Null }
$out = Join-Path $dir 'response.md'
if (Test-Path $out) { Write-Output "EXISTS $out (not overwritten)"; exit 1 }
$t = Get-Clipboard -Raw
if ([string]::IsNullOrWhiteSpace($t)) { Write-Output 'EMPTY CLIPBOARD'; exit 2 }
if ($t.Length -lt 5000 -or $t -notmatch 'LOG') { Write-Output "CLIPBOARD NOT A REVIEW (chars=$($t.Length)); nothing saved"; exit 3 }
foreach ($f in (Get-ChildItem $root -Recurse -Filter response.md)) { if ([System.IO.File]::ReadAllText($f.FullName) -eq $t) { Write-Output "DUPLICATE of $($f.FullName); nothing saved"; exit 4 } }
[System.IO.File]::WriteAllText($out, $t, (New-Object System.Text.UTF8Encoding($false)))
$h = (Get-FileHash -Algorithm SHA256 $out).Hash.Substring(0,16).ToLower()
Write-Output "SAVED $out chars=$($t.Length) sha16=$h"
