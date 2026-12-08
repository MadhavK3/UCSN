# Frontend start script for Indradhanu project
$ErrorActionPreference = "Stop"

$frontendDir = Join-Path $PSScriptRoot "frontend"

Push-Location $frontendDir
try {
    Write-Host "Starting Indradhanu frontend dev server..."
    npm run dev
} finally {
    Pop-Location
}
