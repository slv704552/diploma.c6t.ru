@echo off
setlocal enabledelayedexpansion

echo.
echo ========================================
echo    AI TEAM PRO - Professional AI Team
echo ========================================
echo.

REM Проверка Python
where python >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found! Please install Python 3.11+
    pause
    exit /b 1
)

REM ====== ШАГ 1: ЗАПУСК OMNIROUTE ======
echo [1/4] Starting OmniRoute...
start "OmniRoute" cmd /k omniroute

REM Ожидание готовности OmniRoute
echo [2/4] Waiting for OmniRoute to be ready...
:wait_omniroute
curl -s http://localhost:20128/v1 >nul 2>&1
if errorlevel 1 (
    timeout /t 1 >nul
    goto wait_omniroute
)
echo       OmniRoute is ready!

REM ====== ШАГ 2: НАСТРОЙКА ПЕРЕМЕННЫХ ======
echo [3/4] Setting up environment...

REM Токен OmniRoute
set "ANTHROPIC_AUTH_TOKEN=sk-23168a82085d432c-660cb7-756504eb"

REM Endpoint OmniRoute
set "ANTHROPIC_BASE_URL=http://localhost:20128/v1"

REM Модель
set "ANTHROPIC_MODEL=kr/claude-sonnet-4.5"

REM Отключение experimental betas
set "CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS=1"

REM Установка зависимостей (если нужно)
if not exist "venv\" (
    echo       Creating virtual environment...
    python -m venv venv
    call venv\Scripts\activate.bat
    echo       Installing dependencies...
    pip install -q -r requirements.txt
) else (
    call venv\Scripts\activate.bat
)

REM ====== ШАГ 3: ЗАПУСК WEB СЕРВЕРА ======
echo [4/4] Starting AI Team Pro Web Server...
echo.
echo ========================================
echo   Server starting on http://localhost:5000
echo ========================================
echo.
echo Opening browser in 3 seconds...

REM Запуск сервера в фоне
start "AI Team Pro Server" cmd /k python backend/server.py

REM Ожидание запуска сервера
timeout /t 3 >nul

REM Открытие браузера
start http://localhost:5000

echo.
echo ========================================
echo   AI Team Pro is running!
echo ========================================
echo.
echo Web Interface: http://localhost:5000
echo.
echo Press Ctrl+C in server window to stop
echo.

pause

endlocal
