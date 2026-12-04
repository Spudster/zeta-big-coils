# Precise scan near zero number 10^12: runs of 100,000 coils each, written to .\data\p1e12a.csv, p1e12b.csv, ...
#
#   cd <this repository>
#   powershell -ExecutionPolicy Bypass -File scripts\precise_1e12.ps1            (20 runs = 2,000,000 coils)
#   powershell -ExecutionPolicy Bypass -File scripts\precise_1e12.ps1 -Runs 3    (the 300,000 coils planned in draft 2)
#
# These files are the data for the window near 10^12. They come from analysis\precise_scan.py, which computes Z
# without the rounding noise of the ZetaCoils scanner (see the top of that file). ZetaCoils itself was also run
# on the first stretch (scripts\run_1e12.ps1 -> data\z1e12*.csv); its files are kept only as a cross-check.
#
# A run whose CSV exists is skipped, so the script can be stopped and started again.
# Each run checks itself (zero count against the smooth count, Z against mpmath at a few points) and stops without
# writing a file if a check fails. Its report goes to results\precise_1e12\<letter>.md / .json / .log.
# Where a ZetaCoils file for the same run exists, the two are compared row by row.
# analysis\precise_summary.py collects the reports into results\precise_scan_1e12.md.
#
# Time: about 2 minutes per run with 12 processes.
#
# Another height: -From <first zero> -Tag <name>. scripts\precise_1e13.ps1 does that for zero number 10^13.
# The files are then data\p<Tag><letter>.csv, the reports results\precise_<Tag>\ and results\precise_scan_<Tag>.md.
# The cost per coil grows like the square root of the height.

param(
    [int]$Runs = 20,
    [long]$From = 1000000000000,
    [int]$Count = 100000,
    [int]$Procs = 12,
    [int]$Validate = 6,
    [string]$Tag = '1e12',
    [string]$Where = '10^12',
    [string]$Script = 'scripts/precise_1e12.ps1'
)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
Push-Location $root
try {
    New-Item -ItemType Directory -Force -Path 'data', "results\precise_$Tag" | Out-Null
    $env:PYTHONIOENCODING = 'utf-8'
    for ($i = 0; $i -lt $Runs; $i++) {
        $letter = [string][char](97 + $i)
        $csv = "data\p$Tag$letter.csv"
        if (Test-Path $csv) { Write-Host "p$Tag${letter}: already done, skipping" -ForegroundColor DarkGray; continue }
        $first = $From + [long]$i * $Count
        $a = @('analysis\precise_scan.py', '--from', "$first", '--count', "$Count", '--out', $csv,
               '--report', "results\precise_$Tag\$letter", '--validate', "$Validate", '--procs', "$Procs")
        # the ZetaCoils file of the same run, if there is one (complete, or with a failed chunk)
        $scanner = @("data\z$Tag$letter.csv", "data\z$Tag$letter.needs_repair.csv") | Where-Object { Test-Path $_ } | Select-Object -First 1
        if ($scanner) { $a += @('--compare', $scanner) }
        # the 30-digit reference of the accuracy test covers the first coils of the first run
        if ($i -eq 0 -and (Test-Path "results\accuracy_$Tag.json")) { $a += @('--reference', "results\accuracy_$Tag.json") }
        Write-Host ("p$Tag{0}: coils #{1:N0} + {2:N0}, started {3:T}" -f $letter, $first, $Count, (Get-Date)) -ForegroundColor Cyan
        & python @a | Out-File -Encoding utf8 "results\precise_$Tag\$letter.log"
        if ($LASTEXITCODE -ne 0) { throw "p$Tag$letter failed (see results\precise_$Tag\$letter.log)" }
    }
    & python analysis\precise_summary.py --dir "results\precise_$Tag" --out "results\precise_scan_$Tag" --where $Where --script $Script
    if ($LASTEXITCODE -ne 0) { throw "summary failed" }
    Write-Host "Done. Summary: results\precise_scan_$Tag.md" -ForegroundColor Green
}
finally { Pop-Location }
