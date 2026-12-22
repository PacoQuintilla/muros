# Copia el paquete de una release a la carpeta de uso de Dropbox (sin .git).
# Uso:  .\sincronizar.ps1 -App placas-ce -Version 1.0.0 -Zip C:\Users\...\Downloads\PLACAS_CE_v1.0.0.zip
param([Parameter(Mandatory)][string]$App, [Parameter(Mandatory)][string]$Version, [Parameter(Mandatory)][string]$Zip)
$base = "D:\Dropbox\0_SOFTWARE\00_APPS_IA\$App"
$ver  = Join-Path $base "versiones\v$Version"
$vig  = Join-Path $base "vigente"
if (Test-Path $ver) { Write-Error "Ya existe $($ver). Una versión publicada no se sobrescribe."; exit 1 }
New-Item -ItemType Directory -Force -Path $ver | Out-Null
Expand-Archive -Path $Zip -DestinationPath $ver
if (Test-Path $vig) { Remove-Item -Recurse -Force $vig }
Copy-Item -Recurse $ver $vig
Set-Content -Path (Join-Path $vig "VERSION_VIGENTE.txt") -Value "$App v$Version"
Write-Host "Copiada $App v$Version a $vig y $ver"
