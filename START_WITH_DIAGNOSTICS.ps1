# Quick Start with Diagnostics - PowerShell Version
# Medical Assistant with Clear Error Messages

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  MEDICAL ASSISTANT - SETUP & TEST" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Step 1: Verify System
Write-Host "[1/4] Verifying system configuration..." -ForegroundColor Yellow
Write-Host "-----------------------------------------------" -ForegroundColor Gray
python verify_setup.py
Write-Host ""

# Step 2: API Key Check
Write-Host "[2/4] Checking OpenAI API key..." -ForegroundColor Yellow
Write-Host "-----------------------------------------------" -ForegroundColor Gray

$apiKey = $env:OPENAI_API_KEY
if ([string]::IsNullOrEmpty($apiKey)) {
    Write-Host "ERROR: OPENAI_API_KEY not set!" -ForegroundColor Red
    Write-Host ""
    Write-Host "To fix:" -ForegroundColor Yellow
    Write-Host "1. Get key from: https://platform.openai.com/account/api-keys"
    Write-Host "2. Set in PowerShell:"
    Write-Host '   $env:OPENAI_API_KEY = "sk-your-key-here"' -ForegroundColor Green
    Write-Host "3. Run this script again"
    Write-Host ""
    Read-Host "Press Enter to exit"
    exit 1
} else {
    Write-Host "OK: OPENAI_API_KEY is set" -ForegroundColor Green
    $prefix = $apiKey.Substring(0, [Math]::Min(20, $apiKey.Length))
    Write-Host "Key prefix: $prefix..." -ForegroundColor Green
    Write-Host ""
}

# Step 3: Start Server
Write-Host "[3/4] Starting server on port 8000..." -ForegroundColor Yellow
Write-Host "-----------------------------------------------" -ForegroundColor Gray
Write-Host "Launching server..." -ForegroundColor Cyan
$process = Start-Process python -ArgumentList "run_server.py" -PassThru
Start-Sleep -Seconds 3
Write-Host "Server started (PID: $($process.Id))" -ForegroundColor Green
Write-Host "Visit: http://localhost:8000" -ForegroundColor Cyan
Write-Host ""

# Step 4: Open Browser
Write-Host "[4/4] Opening browser..." -ForegroundColor Yellow
Write-Host "-----------------------------------------------" -ForegroundColor Gray
Start-Process "http://localhost:8000"
Write-Host ""

# Summary
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Server is running!" -ForegroundColor Green
Write-Host "Visit: http://localhost:8000" -ForegroundColor Cyan
Write-Host ""
Write-Host "Test with:" -ForegroundColor Yellow
Write-Host "- Text: 'What is diabetes?'" -ForegroundColor White
Write-Host "- Image: Upload medical image" -ForegroundColor White
Write-Host "- PDF: Upload medical document" -ForegroundColor White
Write-Host ""
Write-Host "If errors occur, check:" -ForegroundColor Yellow
Write-Host "1. TROUBLESHOOTING.md" -ForegroundColor White
Write-Host "2. ERROR_REFERENCE.md" -ForegroundColor White
Write-Host "3. Run: python verify_setup.py" -ForegroundColor White
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Keep console open
Read-Host "Press Enter to close"
