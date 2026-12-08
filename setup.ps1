# Backend setup script for Indradhanu project
$ErrorActionPreference = "Stop"

$venvPath = Join-Path $PSScriptRoot "backend\.venv"
$requirementsPath = Join-Path $PSScriptRoot "backend\requirements.txt"

if (-not (Test-Path $venvPath)) {
    Write-Host "Creating Python virtual environment at $venvPath..."
    python -m venv $venvPath
} else {
    Write-Host "Virtual environment already exists at $venvPath."
}

$venvPython = Join-Path $venvPath "Scripts\python.exe"
if (Test-Path $venvPython) {
    $pythonCmd = $venvPython
} else {
    $pythonCmd = "python"
}

& $pythonCmd -m pip install --upgrade pip
& $pythonCmd -m pip install -r $requirementsPath

Write-Host "Backend setup complete. Run .\start.ps1 to start the backend server."
