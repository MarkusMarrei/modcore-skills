<#
.SYNOPSIS
    Cross-harness installer for ModCore Agent Skill (Claude Code, Codex, Antigravity, or workspace).
.EXAMPLE
    .\install.ps1 -Target all
    .\install.ps1 -Target claude
    .\install.ps1 -Target workspace -WorkspacePath "C:\src\my-project"
#>
param(
    [ValidateSet("claude", "codex", "antigravity", "workspace", "all")]
    [string]$Target = "all",
    [string]$WorkspacePath = (Get-Location).Path
)

$ErrorActionPreference = "Stop"
$SourceSkill = Join-Path $PSScriptRoot "skills\modcore"

if (-not (Test-Path -LiteralPath (Join-Path $SourceSkill "SKILL.md"))) {
    throw "Cannot find skills\modcore\SKILL.md next to install.ps1"
}

function Install-SkillTo([string]$DestParent, [string]$Label) {
    $DestDir = Join-Path $DestParent "modcore"
    New-Item -ItemType Directory -Force -Path $DestParent | Out-Null
    if (Test-Path -LiteralPath $DestDir) {
        Remove-Item -LiteralPath $DestDir -Recurse -Force
    }
    Copy-Item -LiteralPath $SourceSkill -Destination $DestDir -Recurse -Force
    Write-Host "[ModCore] Installed to $Label -> $DestDir"
}

if ($Target -eq "claude" -or $Target -eq "all") {
    Install-SkillTo (Join-Path $HOME ".claude\skills") "Claude Code"
}
if ($Target -eq "codex" -or $Target -eq "all") {
    Install-SkillTo (Join-Path $HOME ".codex\skills") "OpenAI Codex"
}
if ($Target -eq "antigravity" -or $Target -eq "all") {
    Install-SkillTo (Join-Path $HOME ".gemini\config\skills") "Antigravity"
}
if ($Target -eq "workspace") {
    Install-SkillTo (Join-Path $WorkspacePath ".agents\skills") "Workspace (.agents/skills)"
}
