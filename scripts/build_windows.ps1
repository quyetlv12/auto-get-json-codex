$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
Set-Location $Root

$Python = if ($env:PYTHON_BIN) { $env:PYTHON_BIN } else { "python" }
& $Python -m pip install -q -U -r requirements.txt -r requirements-build.txt
& $Python -m PyInstaller --noconfirm --clean gpt-tool.spec

if (-not (Test-Path "dist\GPT-Tool.exe")) {
    throw "Build completed without dist\GPT-Tool.exe"
}
Write-Host "Built: $Root\dist\GPT-Tool.exe"
