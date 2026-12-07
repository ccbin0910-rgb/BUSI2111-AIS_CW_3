param(
 [Parameter(Mandatory=$true)][string]$PbixPath,
 [Parameter(Mandatory=$true)][string]$TomDllDirectory,
 [Parameter(Mandatory=$true)][string]$OutputDirectory
)
# Read-only export from one identified local Power BI Desktop process.
$ErrorActionPreference='Stop'
$resolved=(Resolve-Path -LiteralPath $PbixPath).Path
$front=@(Get-CimInstance Win32_Process -Filter "Name='PBIDesktop.exe'" | Where-Object {
 $_.CommandLine.Replace('/','\').IndexOf($resolved.Replace('/','\'),[StringComparison]::OrdinalIgnoreCase) -ge 0
})
if($front.Count -ne 1){throw 'Open exactly one Desktop copy at the supplied PBIX path.'}
$back=@(Get-CimInstance Win32_Process -Filter ("Name='msmdsrv.exe' AND ParentProcessId="+$front[0].ProcessId))
if($back.Count -ne 1){throw 'Expected one analysis engine belonging to that Desktop instance.'}
$port=(Get-NetTCPConnection -OwningProcess $back[0].ProcessId -State Listen | Select-Object -First 1).LocalPort
foreach($lib in 'Microsoft.AnalysisServices.Core','Microsoft.AnalysisServices.Tabular.Json','Microsoft.AnalysisServices.Tabular','Microsoft.AnalysisServices.AdomdClient'){
 [void][Reflection.Assembly]::LoadFrom((Join-Path $TomDllDirectory ($lib+'.dll')))
}
[void][IO.Directory]::CreateDirectory($OutputDirectory)
$sv=New-Object Microsoft.AnalysisServices.Tabular.Server
$sv.Connect("Data Source=localhost:$port")
try {
 $definition=[Microsoft.AnalysisServices.Tabular.JsonSerializer]::SerializeDatabase($sv.Databases[0])
 [IO.File]::WriteAllText((Join-Path $OutputDirectory 'model_definition.json'),$definition,(New-Object Text.UTF8Encoding($false)))
} finally {$sv.Disconnect()}
$db=New-Object Microsoft.AnalysisServices.AdomdClient.AdomdConnection("Data Source=localhost:$port")
$db.Open()
try {
 foreach($infile in (Get-ChildItem -LiteralPath (Join-Path $PSScriptRoot 'Queries') -Filter '*.dax')){
  $cmd=$db.CreateCommand();$cmd.CommandTimeout=120;$cmd.CommandText=[IO.File]::ReadAllText($infile.FullName)
  $rr=$cmd.ExecuteReader()
  $out=New-Object IO.StreamWriter((Join-Path $OutputDirectory ($infile.BaseName+'.csv')),$false,(New-Object Text.UTF8Encoding($false)))
  try {
   $header=for($i=0;$i -lt $rr.FieldCount;$i++){'"'+($rr.GetName($i) -replace '^.*?\[','' -replace '\]$','').Replace('"','""')+'"'}
   $out.WriteLine(($header -join ','))
   $n=0
   while($rr.Read()){
    $a=for($i=0;$i -lt $rr.FieldCount;$i++){
     $v=$rr.GetValue($i);if($v -is [DateTime]){$v=$v.ToString('yyyy-MM-dd')}
     '"'+([Convert]::ToString($v,[Globalization.CultureInfo]::InvariantCulture)).Replace('"','""')+'"'
    }
    $out.WriteLine(($a -join ','));$n++
   }
   Write-Output ($infile.BaseName+" "+$n)
  } finally {$out.Dispose();$rr.Dispose();$cmd.Dispose()}
 }
} finally {$db.Close()}
Write-Output 'Native data and model definitions exported; the Desktop model was not changed.'
