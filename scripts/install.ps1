<#
.SYNOPSIS
  Copy cinema skills into a Claude Code skills directory (Windows PowerShell 5.1+ / PowerShell 7).

.EXAMPLE
  .\scripts\install.ps1                                   # all skills -> $HOME\.claude\skills
.EXAMPLE
  .\scripts\install.ps1 -Discipline color-grading,editing # only these disciplines
.EXAMPLE
  .\scripts\install.ps1 -Project C:\films\my-film         # -> C:\films\my-film\.claude\skills

.NOTES
  Skills are installed flat (<target>\<skill-name>\SKILL.md), which is the layout
  Claude Code discovers. Existing folders with the same name are replaced.
#>
param(
  [string[]]$Discipline = @(),
  [string]$Project = ""
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
$skillsRoot = Join-Path $root "skills"

if ($Project) {
  $target = Join-Path (Resolve-Path $Project).Path ".claude\skills"
} else {
  $target = Join-Path $HOME ".claude\skills"
}

if ($Discipline.Count -eq 0) {
  $Discipline = Get-ChildItem -Path $skillsRoot -Directory | ForEach-Object { $_.Name }
}

New-Item -ItemType Directory -Force -Path $target | Out-Null
$installed = 0
foreach ($d in $Discipline) {
  $dir = Join-Path $skillsRoot $d
  if (-not (Test-Path $dir -PathType Container)) { throw "unknown discipline: $d" }
  foreach ($skill in Get-ChildItem -Path $dir -Directory) {
    if (-not (Test-Path (Join-Path $skill.FullName "SKILL.md"))) { continue }
    $dest = Join-Path $target $skill.Name
    if (Test-Path $dest) { Remove-Item -Recurse -Force -Confirm:$false $dest }
    Copy-Item -Recurse -Path $skill.FullName -Destination $dest
    Write-Host "  + $($skill.Name)  ($d)"
    $installed++
  }
}

if ($installed -eq 0) {
  Write-Host "No skills found yet in: $($Discipline -join ', ') - the library is still being filled."
} else {
  Write-Host "Installed $installed skill(s) into $target (restart Claude Code or run /skills to see them)."
}
