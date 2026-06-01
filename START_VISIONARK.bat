@echo off
title VisionArk AI System

echo =====================================
echo     VISIONARK AI - STARTING
echo =====================================
echo.

:: Check Python
python --version >nul 2>&1
IF %ERRORLEVEL% NEQ 0 (
    echo Python not found! Install Python 3.10+
    pause
    exit
)

:: Create venv if not exists
IF NOT EXIST venv (
    echo Creating virtual environment...
    py -3.10 -m venv venv
)

:: Activate venv
call venv\Scripts\activate

:: Install dependencies only once
IF NOT EXIST venv\installed.flag (
    python -m ensurepip
    python -m pip install --upgrade setuptools
    python -m pip install -r requirements.txt
    echo done > venv\installed.flag
)

echo.
echo Starting VisionArk...
echo.

:: Open browser after delay
start "" cmd /c "timeout /t 4 >nul && start http://localhost:8000"

:: Run server
python -m uvicorn api_server:app --host 0.0.0.0 --port 8000

pause
