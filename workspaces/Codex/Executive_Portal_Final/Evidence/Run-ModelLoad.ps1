param(
    [Parameter(Mandatory)][string]$Driver,
    [Parameter(Mandatory)][string]$WindowTitle,
    [ValidateRange(1, 4)][int]$Sessions = 4,
    [ValidateRange(1, 5)][int]$Passes = 2
)
# PowerShell 7. Each client uses its own connection to the named Desktop file.
$ErrorActionPreference = 'Stop'
$front = @(Get-Process -Name PBIDesktop | Where-Object MainWindowTitle -like "*$WindowTitle*")
if ($front.Count -ne 1) { throw 'Expected one matching Desktop window.' }
$engine = @(Get-CimInstance Win32_Process -Filter "Name='msmdsrv.exe'" | Where-Object ParentProcessId -eq $front[0].Id)
if ($engine.Count -ne 1) { throw 'Expected one model engine for that window.' }
$port = @(Get-NetTCPConnection -State Listen -OwningProcess $engine[0].ProcessId |
    Where-Object LocalAddress -in '127.0.0.1', '::1' | Select-Object -ExpandProperty LocalPort -Unique)
if ($port.Count -ne 1) { throw 'Expected one loopback model port.' }
$connectionString = "Data Source=localhost:$($port[0])"
$tests = Get-Content -Raw -LiteralPath (Join-Path $PSScriptRoot 'model_checks.json') | ConvertFrom-Json
$gate = [System.Threading.Barrier]::new($Sessions)
try {
    $results = 0..($Sessions-1) | ForEach-Object -Parallel {
        $ErrorActionPreference = 'Stop'
        $worker = $_
        $cases = $using:tests
        $gate = $using:gate
        $driverPath = $using:Driver
        [void][Reflection.Assembly]::LoadFrom($driverPath)
        $db = [Microsoft.AnalysisServices.AdomdClient.AdomdConnection]::new($using:connectionString)
        try {
            $db.Open()
            if (!$gate.SignalAndWait(20000)) { throw 'Client start barrier timed out.' }
            for ($p = 0; $p -lt $using:Passes; $p++) {
                for ($i = 0; $i -lt $cases.Count; $i++) {
                    $case = $cases[($i + 4*$worker + $p) % $cases.Count]
                    $actual = @()
                    $detail = ''
                    $status = 'PASS'
                    $command = $db.CreateCommand()
                    $command.CommandTimeout = 20
                    $command.CommandText = $case.dax
                    $reader = $null
                    $start = [DateTime]::UtcNow
                    $timer = [Diagnostics.Stopwatch]::StartNew()
                    try {
                        $reader = $command.ExecuteReader()
                        if (!$reader.Read() -or $reader.FieldCount -ne $case.expected.Count) { throw 'Unexpected row shape.' }
                        for ($col=0; $col -lt $reader.FieldCount; $col++) { $actual += $reader.GetValue($col) }
                        if ($reader.Read()) { throw 'More than one result row.' }
                        for ($col=0; $col -lt $actual.Count; $col++) {
                            $expected = $case.expected[$col]
                            $value = $actual[$col]
                            if ($value -is [DBNull]) { throw "Unexpected blank in column $col." }
                            if ($expected -is [bool]) {
                                if ($value -isnot [bool] -or $value -ne $expected) { throw "Boolean mismatch in column $col." }
                            } elseif ([decimal]$value -ne [decimal]$expected) { throw "Numeric mismatch in column $col." }
                        }
                    } catch { $status = 'FAIL'; $detail = $_.Exception.GetBaseException().Message }
                    finally {
                        if ($reader) { $reader.Dispose() }
                        $timer.Stop()
                        $command.Dispose()
                    }
                    [pscustomobject]@{
                        worker=$worker+1; pass=$p+1; case=$case.name; start_utc=$start.ToString('o')
                        end_utc=[DateTime]::UtcNow.ToString('o'); elapsed_ms=[math]::Round($timer.Elapsed.TotalMilliseconds,3)
                        expected=($case.expected -join '|'); actual=($actual -join '|'); status=$status; detail=$detail
                    }
                }
            }
        } finally { $db.Dispose() }
    } -ThrottleLimit $Sessions
} finally { $gate.Dispose() }
$results | Sort-Object start_utc | Export-Csv -NoTypeInformation -Encoding utf8 -LiteralPath (Join-Path $PSScriptRoot 'model_load.csv')
$failures = @($results | Where-Object status -ne 'PASS')
$times = @($results.elapsed_ms | Sort-Object)
[pscustomobject]@{ queries=$times.Count; sessions=$Sessions; scenarios=$tests.Count; failures=$failures.Count
    p50_ms=$times[[math]::Ceiling($times.Count*0.5)-1]; p95_ms=$times[[math]::Ceiling($times.Count*0.95)-1]; max_ms=$times[-1] }
if ($failures.Count) { $failures | Select-Object -Unique case,actual,expected,detail; exit 1 }
if ($results.Count -ne $Sessions*$Passes*$tests.Count) { throw 'Missing client results.' }
