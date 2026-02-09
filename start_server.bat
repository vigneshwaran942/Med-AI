@echo off
REM Medical Assistant - Quick Start Script
echo ============================================================
echo Medical Assistant - Starting Server
echo ============================================================
echo.
echo Opening at: http://127.0.0.1:8000/chat
echo.

cd /d %~dp0

echo Starting server...
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000

pause
