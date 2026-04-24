@echo off
chcp 65001 >nul
setlocal enabledelayedexpansion

echo.
echo ========================================
echo    AI TEAM PRO - Professional AI Team
echo ========================================
echo.

REM Проверка Python
where python >nul 2>&1
if errorlevel 1 (
    echo ❌ ОШИБКА: Python не найден! Установите Python 3.11+
    pause
    exit /b 1
)

echo ✓ Python найден
python --version

REM ====== ШАГ 1: ПРОВЕРКА OMNIROUTE ======
echo.
echo [1/5] Проверка OmniRoute...
curl -s http://localhost:20128/v1 >nul 2>&1
if errorlevel 1 (
    echo ⚠ OmniRoute не запущен. Запускаю...
    start "OmniRoute" cmd /k omniroute
    echo Ожидание запуска OmniRoute...
    :wait_omniroute
    timeout /t 1 >nul
    curl -s http://localhost:20128/v1 >nul 2>&1
    if errorlevel 1 goto wait_omniroute
    echo ✓ OmniRoute запущен
) else (
    echo ✓ OmniRoute уже работает
)

REM ====== ШАГ 2: ВИРТУАЛЬНОЕ ОКРУЖЕНИЕ ======
echo.
echo [2/5] Проверка виртуального окружения...
if not exist "venv\" (
    echo Создание виртуального окружения...
    python -m venv venv
    call venv\Scripts\activate.bat
    echo Установка зависимостей...
    pip install -q -r requirements.txt
    echo ✓ Зависимости установлены
) else (
    call venv\Scripts\activate.bat
    echo ✓ Виртуальное окружение активировано
)

REM ====== ШАГ 3: ПЕРЕМЕННЫЕ ОКРУЖЕНИЯ ======
echo.
echo [3/5] Настройка переменных окружения...
set "ANTHROPIC_AUTH_TOKEN=sk-23168a82085d432c-660cb7-756504eb"
set "ANTHROPIC_BASE_URL=http://localhost:20128"
set "ANTHROPIC_MODEL=kr/claude-sonnet-4.5"
set "CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS=1"
echo ✓ Переменные настроены

REM ====== ШАГ 4: ПРОВЕРКА ФАЙЛОВ ======
echo.
echo [4/5] Проверка файлов проекта...
if not exist "templates\index.html" (
    echo ❌ ОШИБКА: Не найден templates\index.html
    pause
    exit /b 1
)
if not exist "static\css\style.css" (
    echo ❌ ОШИБКА: Не найден static\css\style.css
    pause
    exit /b 1
)
if not exist "backend\server.py" (
    echo ❌ ОШИБКА: Не найден backend\server.py
    pause
    exit /b 1
)
echo ✓ Все файлы на месте

REM ====== ШАГ 5: ЗАПУСК СЕРВЕРА ======
echo.
echo [5/5] Запуск веб-сервера...
echo.
echo ========================================
echo   🚀 Запуск на http://localhost:5000
echo ========================================
echo.

REM Запуск сервера в отдельном окне
start "AI Team Pro Server" cmd /k "cd /d %CD% && venv\Scripts\activate.bat && python backend\server.py"

REM Ожидание запуска сервера
echo Ожидание запуска сервера...
timeout /t 3 >nul

REM Проверка доступности сервера
:check_server
curl -s http://localhost:5000/api/status >nul 2>&1
if errorlevel 1 (
    timeout /t 1 >nul
    goto check_server
)

echo ✓ Сервер запущен успешно!
echo.

REM Открытие браузера
start http://localhost:5000

echo.
echo ========================================
echo   ✅ AI Team Pro работает!
echo ========================================
echo.
echo 🌐 Веб-интерфейс: http://localhost:5000
echo 📊 API статус: http://localhost:5000/api/status
echo.
echo Для остановки закройте окно "AI Team Pro Server"
echo.

pause

endlocal
