param([Parameter(Mandatory)][string]$Dir,[Parameter(Mandatory)][string]$Zip,[switch]$Reviewed)
$ErrorActionPreference='Stop'
if(!$Reviewed){throw 'Manual visual and rights review required'}
$source=(Resolve-Path -LiteralPath $Dir).Path
$target=$ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($Zip)
if((Test-Path -LiteralPath $target) -or !$target.EndsWith('.zip') -or $target.StartsWith($source+'\',[StringComparison]::OrdinalIgnoreCase)){throw 'Choose a new ZIP outside the staging folder'}
function Test-VisualHandoff([string]$Folder){
  node "$PSScriptRoot/visual-gate.cjs" check $Folder
  if($LASTEXITCODE -ne 0){throw 'Visual audit failed'}
}
Test-VisualHandoff $source
$files=Get-ChildItem -LiteralPath $source | Where-Object Extension -ne '.zip'
$tmp=Join-Path ([IO.Path]::GetTempPath()) ([guid]::NewGuid().ToString())
New-Item -ItemType Directory -Path $tmp | Out-Null
Compress-Archive -LiteralPath $files.FullName -DestinationPath "$tmp/package.zip"
Expand-Archive -LiteralPath "$tmp/package.zip" -DestinationPath "$tmp/check"
Test-VisualHandoff "$tmp/check"
[IO.File]::Copy("$tmp/package.zip",$target,$false)