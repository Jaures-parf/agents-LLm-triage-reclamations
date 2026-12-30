# Usage : .\outils\lancer_lot.ps1 controle
#     ou : .\outils\lancer_lot.ps1 remis D013 D014 D017
param(
  [string]$type,
  [Parameter(ValueFromRemainingArguments = $true)][string[]]$dossiers
)
New-Item -ItemType Directory -Force -Path sorties\lignes, sorties\traces, sorties\journaux | Out-Null
if ($type -eq "controle") {
  $dossiers = Get-ChildItem donnees\dossiers_controle\*.md | ForEach-Object { $_.BaseName }
}
foreach ($d in $dossiers) {
  if (Test-Path "sorties\lignes\$d.csv") { Write-Host "$d : deja traite"; continue }
  Write-Host "=== $d $(Get-Date -Format HH:mm:ss)"
  opencode run --agent rivemont-orchestrateur "Traite le dossier $d" *> "sorties\journaux\$d.log"
  if (Test-Path "sorties\lignes\$d.csv") { Write-Host "    ok" } else { Write-Host "    ECHEC, voir sorties\journaux\$d.log" }
  Start-Sleep -Seconds 30
}