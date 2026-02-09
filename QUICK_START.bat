@echo off
REM Medical Assistant - Quick Start Guide
setlocal enabledelayedexpansion

cls
echo ============================================================
echo   🏥 Medical Assistant - Quick Start Guide
echo ============================================================
echo.

echo OPTION 1: Start Server with Python
echo ------------------------------------
echo Copy and paste this in PowerShell:
echo.
echo   cd C:\Users\hp\Desktop\medical
echo   python run_server.py
echo.

echo OPTION 2: Using Python Directly
echo ---------------------------------
echo Copy and paste this in PowerShell:
echo.
echo   cd C:\Users\hp\Desktop\medical
echo   python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
echo.

echo OPTION 3: Run with Double-Click
echo --------------------------------
echo Double-click this file:
echo   C:\Users\hp\Desktop\medical\start_server.bat
echo.

echo AFTER STARTING SERVER
echo =====================
echo.
echo 1. Open your browser
echo 2. Go to: http://127.0.0.1:8000/chat
echo 3. Start chatting!
echo.

echo ============================================================
echo Features:
echo ✅ Text Chat - Ask medical questions
echo ✅ Image Upload - Upload medical images/PDFs
echo ✅ Structured Responses - Get What/Reminders/Solutions
echo ============================================================
echo.
echo More info: Read COMPLETE_GUIDE.md
echo.
pause
