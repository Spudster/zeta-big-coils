# Phase 2: new zeta scans for ZetaCoilStats, run on this PC.
#
#   cd <this repository>
#   powershell -ExecutionPolicy Bypass -File scripts\run_phase2.ps1
#
# Runs the ZetaCoils scanner (the folder ZetaCoils\ of this repository), one height at a time, writing CSVs into .\data\.
# Skips any run whose CSV already exists, so you can stop it and start it again.
# Every run must exit with code 0 (count check passed); the script stops on the first failure.
# When the scans are done it runs the precision spot-checks and the analysis (needs Python with numpy, matplotlib, mpmath).

param(
    [int]$Threads = [Environment]::ProcessorCount,
    [switch]$SkipAnalysis
)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$scanner = Join-Path $root 'ZetaCoils'
$data = Join-Path $root 'data'
New-Item -ItemType Directory -Force -Path $data | Out-Null

# name, first coil, number of coils. The two "b" runs continue the existing 10^7 and 10^8 data so each becomes one long window.
# Ordered so the most informative (highest) heights finish early. Lower the counts if it's too slow on this PC.
$runs = @(
    @{ Name = 'z1e10'; From = 10000000000; Count = 100000 },
    @{ Name = 'z1e9';  From = 1000000000;  Count = 300000 },
    @{ Name = 'z3e8';  From = 300000000;   Count = 300000 },
    @{ Name = 'z1e8b'; From = 100100000;   Count = 900000 },
    @{ Name = 'z3e7';  From = 30000000;    Count = 500000 },
    @{ Name = 'z1e7b'; From = 10200000;    Count = 800000 }
)

Write-Host "Building ZetaCoils..." -ForegroundColor Cyan
dotnet build -c Release $scanner | Out-Null
if ($LASTEXITCODE -ne 0) { throw "dotnet build failed" }
$dll = Get-ChildItem -Path (Join-Path $scanner 'bin\Release') -Recurse -Filter 'ZetaCoils.dll' | Select-Object -First 1
if (-not $dll) { throw "ZetaCoils.dll not found after build" }

$log = Join-Path $data 'runs.log'
foreach ($r in $runs) {
    $csv = Join-Path $data ($r.Name + '.csv')
    if (Test-Path $csv) { Write-Host "$($r.Name): already done, skipping" -ForegroundColor DarkGray; continue }
    $tmp = $csv + '.partial'
    $start = Get-Date
    Write-Host ("{0}: coils #{1:N0} + {2:N0}, {3} threads, started {4:T}" -f $r.Name, $r.From, $r.Count, $Threads, $start) -ForegroundColor Cyan
    & dotnet $dll.FullName --from $r.From --count $r.Count --chunk 2000 --threads $Threads --out $tmp
    $code = $LASTEXITCODE
    $mins = ((Get-Date) - $start).TotalMinutes
    Add-Content $log ("{0} from {1} count {2} exit {3} minutes {4:N1}" -f $r.Name, $r.From, $r.Count, $code, $mins)
    if ($code -ne 0) { throw "$($r.Name) failed with exit code $code (3 = count check failed). Not keeping its output." }
    Move-Item -Force $tmp $csv
    Write-Host ("{0}: done in {1:N1} min" -f $r.Name, $mins) -ForegroundColor Green
}

if ($SkipAnalysis) { return }

Write-Host "Precision spot-checks against mpmath..." -ForegroundColor Cyan
$zf = Join-Path $root '..\ZetaFunction\data'
Push-Location $root
$csvs = @(Get-ChildItem data\*.csv | ForEach-Object FullName)
if ($csvs.Count -gt 0) {
    $spot = python analysis\spotcheck.py @csvs --n 10
    $spot
    $spot | Set-Content -Encoding ascii results\phase2_spotcheck.txt
}

Pop-Location

# statistics for every window, comparison with random matrices, fits, tables and figures
& (Join-Path $PSScriptRoot 'analyze.ps1')
