@echo off
setlocal
title Tawazon Launcher

cd /d "%~dp0"

where python >nul 2>nul
if errorlevel 1 (
  echo Python is not installed or is not available in PATH.
  echo Install Python 3.10 or newer, then run this file again.
  pause
  exit /b 1
)

echo.
echo Starting Tawazon...
echo Backend:  http://127.0.0.1:8000
echo Frontend: http://127.0.0.1:5500
echo.

start "Tawazon Backend" /D "%~dp0" cmd /k "python -m uvicorn backend.main:app --reload"
timeout /t 3 /nobreak >nul
start "Tawazon Frontend" /D "%~dp0frontend" cmd /k "python -m http.server 5500"
timeout /t 2 /nobreak >nul
start "" "http://127.0.0.1:5500/login.html"

echo Tawazon is running. Keep the two opened terminal windows running.
pause
