# Makes the upload package for arXiv or a journal: the folder submission\ and submission\bigcoils_source.zip.
#
#   powershell -ExecutionPolicy Bypass -File scripts\make_submission.ps1
#
# The package is self-contained: paper.tex and the four figures it uses, all in one folder.
#   - paper.tex is docs\paper.tex without its comment lines (the source of an arXiv paper is public) and with the
#     figures read from the same folder.
#   - The figures are copied from results\.
# It is then compiled inside the folder, as a check that nothing outside is needed. The PDF of that check goes to
# data\texbuild\submission; the PDF to read is docs\paper.pdf (scripts\build_paper.ps1).
# Run analysis\check_paper_tex.py before this: it compares docs\paper.tex with docs\paper.md.

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$mik = Join-Path $env:LOCALAPPDATA 'Programs\MiKTeX\miktex\bin\x64'
if (-not (Test-Path (Join-Path $mik 'pdflatex.exe'))) { throw "pdflatex not found in $mik. Install MiKTeX first (see scripts\build_paper.ps1)." }
Push-Location $root
$oldPath = $env:PATH
try {
    $sub = 'submission'
    New-Item -ItemType Directory -Force -Path $sub | Out-Null
    Get-ChildItem $sub -File | Remove-Item -Force
    # the source: no comment lines, figures next to it
    $tex = Get-Content 'docs\paper.tex' | Where-Object { $_ -notmatch '^\s*%' }
    $n = @($tex | Where-Object { $_ -match '^\\graphicspath' }).Count
    if ($n -ne 1) { throw "expected one \graphicspath line in docs\paper.tex, found $n" }
    $tex = $tex | Where-Object { $_ -notmatch '^\\graphicspath' }
    [IO.File]::WriteAllLines((Join-Path $root "$sub\paper.tex"), $tex, (New-Object Text.ASCIIEncoding))
    # the figures it names
    $figs = [regex]::Matches(($tex -join "`n"), '\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}') | ForEach-Object { $_.Groups[1].Value } | Sort-Object -Unique
    foreach ($f in $figs) { Copy-Item (Join-Path 'results' $f) (Join-Path $sub $f) }
    # compile inside the folder, with nothing else in reach
    $build = Join-Path $root 'data\texbuild\submission'
    New-Item -ItemType Directory -Force -Path $build | Out-Null
    $env:PATH = "$mik;$env:SystemRoot\System32;$env:SystemRoot"
    Push-Location $sub
    try {
        foreach ($pass in 1..3) {
            & (Join-Path $mik 'pdflatex.exe') -interaction=nonstopmode -halt-on-error "-output-directory=$build" "-aux-directory=$build" paper.tex |
                Out-File -Encoding utf8 (Join-Path $build "pass$pass.txt")
            if ($LASTEXITCODE -ne 0) { throw "pdflatex failed on pass $pass (see data\texbuild\submission\pass$pass.txt)" }
        }
    }
    finally { Pop-Location }
    $warn = Get-Content (Join-Path $build 'pass3.txt') | Select-String -Pattern '^!|LaTeX Warning|Overfull|undefined'
    if ($warn) { Write-Host 'Warnings in the last pass:' -ForegroundColor Yellow; $warn | ForEach-Object { Write-Host "  $_" } }
    # the archive to upload
    $zip = Join-Path $root "$sub\bigcoils_source.zip"
    if (Test-Path $zip) { Remove-Item $zip -Force }
    Compress-Archive -Path (Get-ChildItem $sub -File | Where-Object { $_.Extension -ne '.zip' } | ForEach-Object { $_.FullName }) -DestinationPath $zip
    # TeX wraps long lines of its log, so the line breaks are taken out before looking for the page count
    $flat = (Get-Content (Join-Path $build 'pass3.txt') -Raw) -replace "\r?\n", ''
    $pages = if ($flat -match 'Output written on .*?\((\d+) pages') { $Matches[1] } else { '?' }
    Write-Host ("submission\ holds paper.tex and {0} figures; it compiles alone to {1} pages." -f @($figs).Count, $pages) -ForegroundColor Green
    Write-Host ("Upload file: submission\bigcoils_source.zip, {0:N0} bytes." -f (Get-Item $zip).Length) -ForegroundColor Green
}
finally { $env:PATH = $oldPath; Pop-Location }
