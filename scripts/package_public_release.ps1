Param(
  [string]$SourceDir = "..",
  [string]$OutZip = "../public_release.zip"
)

$src = Resolve-Path $SourceDir
$out = Join-Path $PSScriptRoot $OutZip
if (Test-Path $out) { Remove-Item $out -Force }
Compress-Archive -Path (Join-Path $src "*") -DestinationPath $out -Force
Write-Host "[OK] Package created:" $out
