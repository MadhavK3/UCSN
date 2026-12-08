# Backend start script for Indradhanu project
$ErrorActionPreference = "Stop"

$backendDir = Join-Path $PSScriptRoot "backend"
$venvPython = Join-Path $backendDir ".venv\Scripts\python.exe"

if (Test-Path $venvPython) {
    $pythonCmd = $venvPython
} else {
    $pythonCmd = "python"
}

Push-Location $backendDir
try {
    Write-Host "Starting Indradhanu backend server..."
    & $pythonCmd -m uvicorn main:app --reload
} finally {
    Pop-Location
}
