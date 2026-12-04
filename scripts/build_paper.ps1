# Builds docs\paper.pdf from docs\paper.tex with MiKTeX (pdflatex, three passes).
#
#   powershell -ExecutionPolicy Bypass -File scripts\build_paper.ps1
#
# MiKTeX was installed for this user with:  winget install --id MiKTeX.MiKTeX -e --scope user
# and told to fetch missing packages by itself:  initexmf --set-config-value "[MPM]AutoInstall=1"
#
# The search path is cut down to MiKTeX and Windows for the run. MiKTeX stops with an error when the PATH holds an
# entry that is a file and not a folder, which happens inside Claude Code.
# Auxiliary files go to data\texbuild (ignored by git). The checks that need no LaTeX are in
# analysis\check_paper_tex.py; run that first.

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$mik = Join-Path $env:LOCALAPPDATA 'Programs\MiKTeX\miktex\bin\x64'
if (-not (Test-Path (Join-Path $mik 'pdflatex.exe'))) { throw "pdflatex not found in $mik. Install MiKTeX first (see the top of this script)." }
$oldPath = $env:PATH
$env:PATH = "$mik;$env:SystemRoot\System32;$env:SystemRoot"
Push-Location (Join-Path $root 'docs')
try {
    New-Item -ItemType Directory -Force -Path '..\data\texbuild' | Out-Null
    foreach ($pass in 1..3) {
        & (Join-Path $mik 'pdflatex.exe') -interaction=nonstopmode -halt-on-error '-aux-directory=..\data\texbuild' paper.tex |
            Out-File -Encoding utf8 "..\data\texbuild\pass$pass.txt"
        if ($LASTEXITCODE -ne 0) { throw "pdflatex failed on pass $pass (see data\texbuild\pass$pass.txt)" }
    }
    $log = Get-Content '..\data\texbuild\pass3.txt'
    $warn = $log | Select-String -Pattern '^!|LaTeX Warning|Overfull|undefined'
    if ($warn) { Write-Host 'Warnings in the last pass:' -ForegroundColor Yellow; $warn | ForEach-Object { Write-Host "  $_" } }
    else { Write-Host 'No warnings in the last pass.' -ForegroundColor Green }
    $pdf = Get-Item 'paper.pdf'
    Write-Host ("Wrote docs\paper.pdf, {0:N0} bytes." -f $pdf.Length) -ForegroundColor Green
}
finally { Pop-Location; $env:PATH = $oldPath }
