@echo off
REM Quick Start - Medical Assistant with Clear Error Messages

echo ========================================
echo  MEDICAL ASSISTANT - SETUP & TEST
echo ========================================
echo.

REM Step 1: Verify System
echo [1/4] Verifying system configuration...
echo -----------------------------------------------
python verify_setup.py
echo.

REM Step 2: API Key Check
echo [2/4] Checking OpenAI API key...
echo -----------------------------------------------
if "%OPENAI_API_KEY%"=="" (
    echo ERROR: OPENAI_API_KEY not set!
    echo.
    echo To fix:
    echo 1. Get key from: https://platform.openai.com/account/api-keys
    echo 2. Set in PowerShell:
    echo    $env:OPENAI_API_KEY = "sk-your-key-here"
    echo 3. Run this script again
    echo.
    pause
    exit /b 1
) else (
    echo OK: OPENAI_API_KEY is set
    echo Key prefix: %OPENAI_API_KEY:~0,20%...
    echo.
)

REM Step 3: Start Server
echo [3/4] Starting server on port 8000...
echo -----------------------------------------------
start python run_server.py
timeout /t 3 /nobreak
echo Server started. Visit: http://localhost:8000
echo.

REM Step 4: Open Browser
echo [4/4] Opening browser...
echo -----------------------------------------------
start http://localhost:8000

echo.
echo ========================================
echo Server is running! 
echo Visit: http://localhost:8000
echo.
echo Test with:
echo - Text questions: "What is diabetes?"
echo - Image uploads: Choose medical image
echo - PDF uploads: Choose medical document
echo.
echo If you get errors, check:
echo 1. TROUBLESHOOTING.md
echo 2. ERROR_REFERENCE.md
echo 3. Run: python verify_setup.py
echo ========================================
echo.
pause
