@echo off
REM ═══════════════════════════════════════════════════════════════
REM MP Online / Cyber Café Management System - Startup Script
REM ═══════════════════════════════════════════════════════════════

echo.
echo ═══════════════════════════════════════════════════════════════
echo   MP Online ^& Cyber Cafe Management System
echo   Starting Server...
echo ═══════════════════════════════════════════════════════════════
echo.

REM Check if Python is installed
where python >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python from https://www.python.org/
    pause
    exit /b 1
)

echo [√] Python found

REM Check if Flask is installed
pip show Flask >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo.
    echo [!] Flask not found. Installing dependencies...
    pip install -r requirements.txt
    if %ERRORLEVEL% NEQ 0 (
        echo ERROR: Failed to install dependencies
        pause
        exit /b 1
    )
    echo [√] Dependencies installed
)

echo [√] Flask installed
echo.
echo Starting application...
echo.
echo ───────────────────────────────────────────────────────────────
echo   Open your browser and go to:
echo   http://localhost:5000
echo.
echo   To access from other devices on the network:
echo   http://YOUR_PC_IP:5000
echo.
echo   Press Ctrl+C to stop the server
echo ───────────────────────────────────────────────────────────────
echo.

REM Run the Flask application
python app.py

pause
