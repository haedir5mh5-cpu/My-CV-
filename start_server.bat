@echo off
REM Start Reservoir Petrophysics Web Server
REM This batch file runs the Python web server

echo.
echo ========================================
echo Reservoir Petrophysics Web Application
echo ========================================
echo.

python server.py

if errorlevel 1 (
    echo.
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python first or run: python server.py
    echo.
    pause
)
