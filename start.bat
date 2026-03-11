@echo off
REM SentinelAI start script for Windows

echo Starting SentinelAI...
echo.

REM Start backend
echo Starting backend...
cd backend
call venv\Scripts\activate.bat
start "SentinelAI Backend" python -m uvicorn app.main:app --host 0.0.0.0 --port 8000

REM Wait a bit for backend to start
timeout /t 3 /nobreak

REM Start frontend
echo Starting frontend...
cd ..\frontend
start "SentinelAI Frontend" cmd /k npm run dev

echo.
echo ================================
echo SentinelAI Started
echo ================================
echo.
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo API Docs: http://localhost:8000/docs
echo.
echo Close the terminal windows to stop services
echo.

REM Keep this window open
pause
