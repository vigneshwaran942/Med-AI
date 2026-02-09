@echo off
REM Medical Chatbot Startup Script
cls
echo.
echo ============================================================
echo   🏥 Medical Chatbot - Quick Start
echo ============================================================
echo.

REM Get the directory where this script is located
cd /d "%~dp0"

echo ⏳ Starting chatbot server...
echo.

REM Set API key and start server in background
start "Medical Assistant Server" cmd /k "title Medical Assistant Server ^& python run_server.py"

echo ✅ Server starting...
timeout /t 3 /nobreak

REM Open browser
echo 🌐 Opening chat interface...
start "" "http://localhost:8000/chat"

echo.
echo ✅ CHATBOT STARTED SUCCESSFULLY!
echo.
echo 📱 Chat Interface: http://localhost:8000/chat
echo 🧪 Quick Test: http://localhost:8000/chat
echo.
echo 💡 Tips:
echo   - Ask any medical, vitamin, protein, or nutrition question
echo   - Use Ctrl+C in the server window to stop
echo.
pause
