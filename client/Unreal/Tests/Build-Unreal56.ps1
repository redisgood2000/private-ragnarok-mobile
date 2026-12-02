[CmdletBinding()]
param(
    [string]$ProjectPath = (Join-Path $PSScriptRoot "..\RagnarokMobile.uproject"),
    [string]$EngineRoot = $env:UE_ROOT,
    [ValidateSet("Development", "DebugGame", "Shipping")]
    [string]$Configuration = "Development"
)

$ErrorActionPreference = "Stop"

if ([string]::IsNullOrWhiteSpace($EngineRoot)) {
    throw "UE_ROOT is not set. Point it to your Unreal Engine 5.6 installation."
}

$buildScript = Join-Path $EngineRoot "Engine\Build\BatchFiles\Build.bat"
if (-not (Test-Path -LiteralPath $buildScript)) {
    throw "Unreal Build.bat not found: $buildScript"
}

$resolvedProject = (Resolve-Path -LiteralPath $ProjectPath).Path
$project = Get-Content -LiteralPath $resolvedProject -Raw | ConvertFrom-Json
if ($project.EngineAssociation -ne "5.6") {
    throw "Expected EngineAssociation 5.6, found '$($project.EngineAssociation)'."
}

Write-Host "Building RagnarokMobileEditor Win64 $Configuration"
Write-Host "Engine: $EngineRoot"
Write-Host "Project: $resolvedProject"

& $buildScript "RagnarokMobileEditor" "Win64" $Configuration "-Project=$resolvedProject" -WaitMutex -NoHotReloadFromIDE
if ($LASTEXITCODE -ne 0) {
    throw "Unreal Editor build failed with exit code $LASTEXITCODE."
}

$module = Join-Path (Split-Path -Parent $resolvedProject) "Binaries\Win64\UnrealEditor-RagnarokMobile.dll"
if (-not (Test-Path -LiteralPath $module)) {
    throw "Build returned success but expected module is missing: $module"
}

Write-Host "SUCCESS: $module"
