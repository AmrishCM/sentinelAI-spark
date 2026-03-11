@echo off
REM 🤖 SentinelAI - Auto Live Data Feeder (Windows Batch Script)
REM Run this to start feeding live data to SentinelAI

echo.
echo ╔════════════════════════════════════════════════════════════╗
echo ║  🤖 SentinelAI Live Data Feeder                            ║
echo ║  Automatically generate and upload network logs            ║
echo ╚════════════════════════════════════════════════════════════╝
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/downloads/
    pause
    exit /b 1
)

echo ✅ Python found
echo.

REM Check if Docker is running
docker ps >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: Docker is not running
    echo Please start Docker Desktop and run: docker-compose up
    pause
    exit /b 1
)

echo ✅ Docker is running
echo.

REM Menu
echo Select configuration:
echo.
echo   1) Default - Normal traffic + 30%% attacks (10s interval) [RECOMMENDED]
echo   2) Custom - You configure settings
echo   3) High Volume - 1s interval, 50%% attacks (STRESS TEST)
echo   4) Continuous Attacks - 80%% attacks (DEMO MODE)
echo.

set /p choice="Enter option (1-4) [default: 1]: "
if "%choice%"=="" set choice=1

if "%choice%"=="1" (
    echo.
    echo 🚀 Starting with DEFAULT settings...
    echo    - Interval: 10 seconds
    echo    - Attack ratio: 30%%
    echo    - Batch size: 3 logs
    echo.
    python auto_feed_live_data.py 1
    goto done
)

if "%choice%"=="3" (
    echo.
    echo 🚀 Starting with HIGH VOLUME settings...
    echo    - Interval: 1 second
    echo    - Attack ratio: 50%%
    echo    - Batch size: 10 logs
    echo.
    python auto_feed_live_data.py 3
    goto done
)

if "%choice%"=="4" (
    echo.
    echo 🚀 Starting with CONTINUOUS ATTACK settings...
    echo    - Interval: 2 seconds
    echo    - Attack ratio: 80%%
    echo    - Batch size: 5 logs
    echo.
    python auto_feed_live_data.py 4
    goto done
)

if "%choice%"=="2" (
    echo.
    echo 🚀 Starting custom configuration...
    python auto_feed_live_data.py 2
    goto done
)

echo ❌ Invalid option. Using default.
python auto_feed_live_data.py 1

:done
echo.
echo 📊 Check your dashboard at: http://localhost:3000
echo 📖 More info: AUTO_FEEDER_GUIDE.md
pause
