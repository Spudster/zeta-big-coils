# Scan near zero number 10^12: three consecutive runs of 100,000 coils each, written to .\data\.
#
#   cd <this repository>
#   powershell -ExecutionPolicy Bypass -File scripts\run_1e12.ps1
#
# Why three runs: each one is usable on its own, so a stop after the first or second still leaves a window.
# analysis\stats.py joins them with "data\z1e12a.csv+data\z1e12b.csv+data\z1e12c.csv".
# A run whose output already exists is skipped, so the script can be stopped and started again.
#
# What a run leaves behind:
#   exit code 0 (count check passed in every chunk)   ->  data\<name>.csv
#   exit code 3 (count check failed in some chunk)    ->  data\<name>.needs_repair.csv, and the script goes on
#   anything else                                     ->  the script stops
# A file that needs repair is NOT usable as it is: the zeros in the failed chunks are mislabeled.
# analysis\repair_scan.py finds those stretches, rescans them with a more precise Z and writes <name>.csv.
# The scanner's own summary (how many chunks failed) is kept in data\<name>.scan.txt.
#
# Why chunks of 500: at this height the scanner's rounding noise in Z is about 1e-3. Where two zeros are
# very close, Z stays inside that noise between them and the scanner can count fake zeros. That spoils the
# whole chunk, so small chunks keep the damage small. (Run a used chunks of 2,000 and lost one of 51.)
#
# Time: about 95 minutes per run on 20 threads.
# Accuracy at this height was checked beforehand: results\accuracy_1e12.md.
# Do not use this scanner above zero 10^12: it works in double precision and its noise in Z grows with t.
#
# The PC is kept awake while the script runs (nothing is changed permanently; -AllowSleep turns this off).

param(
    [int]$Threads = [Environment]::ProcessorCount,
    [long]$From = 1000000000000,
    [int]$Count = 100000,
    [int]$Chunk = 500,
    [switch]$AllowSleep
)

$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$scanner = Join-Path $root 'ZetaCoils'
$data = Join-Path $root 'data'
New-Item -ItemType Directory -Force -Path $data | Out-Null
$log = Join-Path $data 'runs.log'

if (-not $AllowSleep) {
    # ES_CONTINUOUS (0x80000000) + ES_SYSTEM_REQUIRED (0x1): no idle sleep while this process is alive
    $sig = '[DllImport("kernel32.dll")] public static extern uint SetThreadExecutionState(uint esFlags);'
    $power = Add-Type -MemberDefinition $sig -Name 'Power' -Namespace 'ZetaCoilStats' -PassThru
    [void]$power::SetThreadExecutionState([uint32]2147483649)
}

$runs = @(
    @{ Name = 'z1e12a'; From = $From;              Count = $Count },
    @{ Name = 'z1e12b'; From = $From + $Count;     Count = $Count },
    @{ Name = 'z1e12c'; From = $From + 2 * $Count; Count = $Count }
)

try {
    Write-Host "Building ZetaCoils..." -ForegroundColor Cyan
    dotnet build -c Release $scanner | Out-Null
    if ($LASTEXITCODE -ne 0) { throw "dotnet build failed" }
    $dll = Get-ChildItem -Path (Join-Path $scanner 'bin\Release') -Recurse -Filter 'ZetaCoils.dll' | Select-Object -First 1
    if (-not $dll) { throw "ZetaCoils.dll not found after build" }

    $repair = @()
    foreach ($r in $runs) {
        $csv = Join-Path $data ($r.Name + '.csv')
        $raw = Join-Path $data ($r.Name + '.needs_repair.csv')
        if (Test-Path $csv) { Write-Host "$($r.Name): already done, skipping" -ForegroundColor DarkGray; continue }
        if (Test-Path $raw) { Write-Host "$($r.Name): already scanned (needs repair), skipping" -ForegroundColor DarkGray; $repair += $r.Name; continue }
        $tmp = $csv + '.partial'
        $start = Get-Date
        $Host.UI.RawUI.WindowTitle = "ZetaCoils scan $($r.Name), started $($start.ToString('HH:mm'))"
        Write-Host ("{0}: coils #{1:N0} + {2:N0}, {3} threads, chunks of {4}, started {5:T}" -f $r.Name, $r.From, $r.Count, $Threads, $Chunk, $start) -ForegroundColor Cyan
        Add-Content $log ("{0} from {1} count {2} chunk {3} started {4:yyyy-MM-dd HH:mm}" -f $r.Name, $r.From, $r.Count, $Chunk, $start)
        # the scanner's summary goes to the window and to <name>.scan.txt; its progress counter (stderr) stays in the window
        & dotnet $dll.FullName --from $r.From --count $r.Count --chunk $Chunk --threads $Threads --out $tmp | Tee-Object -FilePath (Join-Path $data ($r.Name + '.scan.txt'))
        $code = $LASTEXITCODE
        $mins = ((Get-Date) - $start).TotalMinutes
        Add-Content $log ("{0} from {1} count {2} exit {3} minutes {4:N1}" -f $r.Name, $r.From, $r.Count, $code, $mins)
        if ($code -eq 3) {
            Move-Item -Force $tmp $raw
            $repair += $r.Name
            Write-Host ("{0}: count check failed in some chunk, kept as {1} ({2:N1} min)" -f $r.Name, (Split-Path -Leaf $raw), $mins) -ForegroundColor Yellow
            continue
        }
        if ($code -ne 0) { throw "$($r.Name) failed with exit code $code." }
        Move-Item -Force $tmp $csv
        Write-Host ("{0}: done in {1:N1} min" -f $r.Name, $mins) -ForegroundColor Green
    }
    $note = if ($repair.Count -gt 0) { " (need repair: " + ($repair -join ', ') + ")" } else { "" }
    Add-Content $log ("z1e12 all runs finished {0:yyyy-MM-dd HH:mm}{1}" -f (Get-Date), $note)
    Write-Host "All three runs are done$note. Next: repair if needed, then statistics for the new window (see docs/note.md, section 10)." -ForegroundColor Green
}
catch {
    Add-Content $log ("z1e12 FAILED {0:yyyy-MM-ddTHH:mm:ss}: {1}" -f (Get-Date), $_)
    throw
}
