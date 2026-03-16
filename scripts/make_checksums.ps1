Param(
  [string]$TargetDir = "..",
  [string]$OutFile = "../SHA256SUMS.txt"
)

$target = Resolve-Path $TargetDir
$out = Join-Path $PSScriptRoot $OutFile
if (Test-Path $out) { Remove-Item $out -Force }

Get-ChildItem -Path $target -Recurse -File |
  Where-Object { $_.Name -ne "SHA256SUMS.txt" } |
  ForEach-Object {
    $hash = Get-FileHash -Path $_.FullName -Algorithm SHA256
    "$($hash.Hash)  $($_.FullName)" | Out-File -FilePath $out -Append -Encoding utf8
  }

Write-Host "[OK] Checksums saved:" $out
