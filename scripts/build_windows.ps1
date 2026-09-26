$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
Set-Location $Root

$Python = if ($env:PYTHON_BIN) { $env:PYTHON_BIN } else { "python" }
& $Python -m pip install -q -U -r requirements.txt -r requirements-build.txt
& $Python -m PyInstaller --noconfirm --clean gpt-tool.spec

if (-not (Test-Path "dist\GPT-Tool\GPT-Tool.exe")) {
    throw "Build completed without dist\GPT-Tool\GPT-Tool.exe"
}
Compress-Archive -Path "dist\GPT-Tool" -DestinationPath "dist\GPT-Tool-Windows.zip" -CompressionLevel Optimal -Force
Write-Host "Built: $Root\dist\GPT-Tool-Windows.zip"
