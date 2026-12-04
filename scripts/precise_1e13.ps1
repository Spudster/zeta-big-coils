# Precise scan near zero number 10^13: 20 runs of 100,000 coils each, written to .\data\p1e13a.csv ... p1e13t.csv
#
#   cd <this repository>
#   powershell -ExecutionPolicy Bypass -File scripts\precise_1e13.ps1
#
# This is the second test window. What the fits to the nine lower windows predict for it was written into
# docs\note.md (section 10, "The next test") before any scan at this height, and so was the size of the window:
# 2,000,000 coils from zero number 10^13 on. Do not extend or cut the window after looking at its B.
#
# Same method and same checks as scripts\precise_1e12.ps1 (which this calls). Reports go to results\precise_1e13\,
# the summary to results\precise_scan_1e13.md. A run whose CSV exists is skipped, so it can be stopped and restarted.
#
# Time: about 3 times that of the window near 10^12 (the sums have 624,000 terms instead of 206,000).

param(
    [int]$Procs = 12
)

& (Join-Path $PSScriptRoot 'precise_1e12.ps1') -Runs 20 -From 10000000000000 -Count 100000 -Procs $Procs -Tag '1e13' -Where '10^13' -Script 'scripts/precise_1e13.ps1'
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
