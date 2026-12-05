# Re-runs every analysis step that turns existing data into the tables and figures used in docs\note.md.
#
#   powershell -ExecutionPolicy Bypass -File scripts\analyze.ps1             (about 15 minutes: the statistics dominate)
#   powershell -ExecutionPolicy Bypass -File scripts\analyze.ps1 -SkipStats  (under a minute: fits, tables and figures only)
#
# It does not rescan zeta (scripts\run_phase2.ps1 does that) and does not regenerate the random-matrix runs
# (analysis\cue.py for results\cue.json, analysis\hybrid.py for results\hybrid_scan.json).

param([switch]$SkipStats)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$zf = Join-Path $root '..\ZetaFunction\data'

function Invoke-Step {
    param([string]$What, [string[]]$Arguments)
    Write-Host $What -ForegroundColor Cyan
    & python @Arguments | Out-Null
    if ($LASTEXITCODE -ne 0) { throw "$What failed (python $($Arguments -join ' '))" }
}

Push-Location $root
try {
    if (-not $SkipStats) {
        # one window per entry; "a+b" joins consecutive runs into one window
        $windows = @(
            "$zf\coils1m_part1.zip",
            "$zf\coils1m_part2.zip",
            "$zf\coils1e7.zip+data\z1e7b.csv",
            "data\z3e7.csv",
            "$zf\coils1e8.zip+data\z1e8b.csv",
            "data\z3e8.csv",
            "data\z1e9.csv",
            "data\z1e10.csv",
            # near zero number 10^12: 20 runs of the precise scan (scripts\precise_1e12.ps1), 2,000,000 coils
            ((97..116 | ForEach-Object { "data\p1e12$([char]$_).csv" }) -join '+'),
            # near zero number 10^13: the same (scripts\precise_1e13.ps1), 2,000,000 coils
            ((97..116 | ForEach-Object { "data\p1e13$([char]$_).csv" }) -join '+'),
            # near zero number 10^14: the same (scripts\precise_1e14.ps1), 2,000,000 coils
            ((97..116 | ForEach-Object { "data\p1e14$([char]$_).csv" }) -join '+')
        )
        # keep only windows whose files exist; a joined window falls back to its first part if the second is missing
        $use = @()
        foreach ($w in $windows) {
            $parts = $w -split '\+'
            $have = @($parts | Where-Object { Test-Path $_ })
            if ($have.Count -eq $parts.Count) { $use += $w }
            elseif ($have.Count -ge 1 -and (Test-Path $parts[0])) { $use += $parts[0]; Write-Host "note: $w incomplete, using $($parts[0]) alone" -ForegroundColor Yellow }
            else { Write-Host "note: skipping $w (not found)" -ForegroundColor Yellow }
        }
        foreach ($size in 'flat', 'reach', '3d', 'gap') {
            Invoke-Step "Statistics, size = $size" (@('analysis\stats.py') + $use + @('--size', $size, '--json', "results\phase2_$size.json"))
        }
        # the first 300,000 coils near zero number 10^12 alone: the sample that was planned before the scan (note, section 6)
        $planned = 'data\p1e12a.csv+data\p1e12b.csv+data\p1e12c.csv'
        if (-not ($planned -split '\+' | Where-Object { -not (Test-Path $_) })) {
            foreach ($size in 'flat', 'reach', '3d', 'gap') {
                Invoke-Step "Statistics of the planned 300,000 coils near 10^12, size = $size" @('analysis\stats.py', $planned, '--size', $size, '--json', "results\z1e12_$size.json")
            }
        }
    }

    Invoke-Step 'CUE limits' @('analysis\cuelimit.py', '--cue', 'results\cue.json', '--out', 'results\cue_limit')
    foreach ($size in 'flat', 'reach', 'gap') {
        $z = "results\phase2_$size.json"
        Invoke-Step "Zeta vs CUE, size = $size" @('analysis\compare.py', '--zeta', $z, '--cue', 'results\cue.json', '--size', $size, '--out', "results\phase2_compare_$size")
        Invoke-Step "Deficit fits, size = $size" @('analysis\fit_alpha.py', '--zeta', $z, '--cue', 'results\cue.json', '--size', $size, '--out', "results\phase2_alpha_$size")
        Invoke-Step "Deficit fits on the copula B, size = $size" @('analysis\fit_alpha.py', '--zeta', $z, '--cue', 'results\cue.json', '--size', $size, '--quantity', 'B_cop', '--out', "results\phase2_alpha_cop_$size")
        # robustness: the same fits with the CUE limit taken from the 1/N^2 fit over N >= 6 instead of N >= 12
        Invoke-Step "Deficit fits with the alternative CUE limit, size = $size" @('analysis\fit_alpha.py', '--zeta', $z, '--cue', 'results\cue.json', '--size', $size, '--nmin', '6', '--out', "results\phase2_alpha_${size}_nmin6")
        Invoke-Step "Copula comparison, size = $size" @('analysis\copula_compare.py', '--zeta', $z, '--cue', 'results\cue.json', '--size', $size, '--out', "results\phase2_copula_$size")
    }
    if (Test-Path 'results\hybrid_scan.json') {
        foreach ($size in 'flat', 'reach') {
            Invoke-Step "Hybrid model report, size = $size" @('analysis\hybrid_report.py', '--scan', 'results\hybrid_scan.json', '--zeta', "results\phase2_$size.json", '--size', $size, '--out', "results\hybrid_report_$size")
        }
    }
    if (Test-Path 'results\slow_wave_cut.json') {
        # the slow-wave report quotes the true values of B, so it is rewritten from its saved JSON
        Invoke-Step 'Slow-wave report' @('analysis\slow_wave_cut.py', '--report', 'results\slow_wave_cut')
        # the predictions made from the windows below zero number 10^12, against the window there
        if (Test-Path 'results\z1e12_flat.json') {
            Invoke-Step 'Test of the predictions, planned 300,000 coils' @('analysis\prediction_test.py', '--window', 'results\z1e12', '--out', 'results\z1e12_test')
        }
        Invoke-Step 'Test of the predictions, whole window' @('analysis\prediction_test.py', '--window', 'results\phase2', '--out', 'results\z1e12x_test')
        # the predictions made from the windows below zero number 10^13, against the window there
        if (Select-String -Path 'results\phase2_flat.json' -Pattern '"first_zero": 10000000000000' -Quiet) {
            Invoke-Step 'Test of the predictions for 10^13' @('analysis\prediction_test.py', '--window', 'results\phase2', '--test-from', '10000000000000', '--out', 'results\z1e13_test')
        }
        # the predictions made from the windows below zero number 10^14, against the window there
        if (Select-String -Path 'results\phase2_flat.json' -Pattern '"first_zero": 100000000000000' -Quiet) {
            Invoke-Step 'Test of the predictions for 10^14' @('analysis\prediction_test.py', '--window', 'results\phase2', '--test-from', '100000000000000', '--out', 'results\z1e14_test')
        }
    }
    Invoke-Step 'Figures' @('analysis\figures.py')
    Write-Host 'Done. Tables are in results\*.md, figures in results\fig*.png.' -ForegroundColor Green
}
finally { Pop-Location }
