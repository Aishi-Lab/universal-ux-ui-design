# SPDX-License-Identifier: MIT · Copyright (c) 2026 Maythasit (Aishi-Lab) · Universal UX/UI Design
# Universal UX/UI Design — Windows installer for every coding agent.
#   powershell -ExecutionPolicy Bypass -File install.ps1               # global
#   powershell -ExecutionPolicy Bypass -File install.ps1 -Project C:\code\myapp
#   powershell -ExecutionPolicy Bypass -File install.ps1 -Uninstall
param([string]$Project = "", [switch]$Uninstall)
$ErrorActionPreference = "Stop"
$Name = "universal-ux-ui-design"
$Src = Split-Path -Parent $MyInvocation.MyCommand.Path
$H = $env:USERPROFILE
$Targets = [ordered]@{
  "Claude Code"                       = "$H\.claude\skills"
  "Codex (OpenAI)"                    = "$H\.codex\skills"
  "Agent standard (Codex, Gemini CLI)"= "$H\.agents\skills"
  "Antigravity / agy"                 = "$H\.gemini\config\skills"
  "Antigravity CLI"                   = "$H\.gemini\antigravity-cli\skills"
  "Antigravity (older)"               = "$H\.gemini\antigravity\skills"
  "Gemini CLI"                        = "$H\.gemini\skills"
  "Cursor"                            = "$H\.cursor\skills"
}
function Place($parent) {
  $dest = Join-Path $parent $Name
  New-Item -ItemType Directory -Force -Path $parent | Out-Null
  if (Test-Path $dest) { Remove-Item -Recurse -Force $dest }
  try { New-Item -ItemType Junction -Path $dest -Target $Src | Out-Null }
  catch { robocopy $Src $dest /E /XD .git sites node_modules dist /NFL /NDL /NJH /NJS | Out-Null }
}
if ($Uninstall) {
  foreach ($d in $Targets.Values) { $p = Join-Path $d $Name; if (Test-Path $p) { Remove-Item -Recurse -Force $p; "removed $p" } }
  exit 0
}
"Installing $Name from $Src"
foreach ($k in $Targets.Keys) {
  $d = $Targets[$k]; $base = Split-Path -Parent $d
  if ($k -notmatch "Claude|Agent standard|Codex" -and -not (Test-Path $base)) { "  - ${k}: not found, skipped"; continue }
  "  + $k -> $d\$Name"; Place $d
}
if ($Project) {
  $P = (Resolve-Path $Project).Path
  Place "$P\.agents\skills"; Place "$P\.claude\skills"
  foreach ($pair in @(@("AGENTS.md","AGENTS.snippet.md"), @("GEMINI.md","GEMINI.snippet.md"), @("CLAUDE.md","AGENTS.snippet.md"), @(".github\copilot-instructions.md","AGENTS.snippet.md"))) {
    $f = Join-Path $P $pair[0]; New-Item -ItemType Directory -Force -Path (Split-Path -Parent $f) | Out-Null
    if ((Test-Path $f) -and (Select-String -Path $f -Pattern "universal-ux-ui-design:start" -Quiet)) { continue }
    Add-Content -Path $f -Value (Get-Content -Raw "$Src\integrations\$($pair[1])"); "  + $($pair[0])"
  }
  New-Item -ItemType Directory -Force -Path "$P\.cursor\rules","$P\.windsurf\rules" | Out-Null
  Copy-Item "$Src\integrations\cursor-rule.mdc" "$P\.cursor\rules\$Name.mdc" -Force
  Copy-Item "$Src\integrations\windsurf-rule.md" "$P\.windsurf\rules\$Name.md" -Force
}
"Done. Restart your agent."
