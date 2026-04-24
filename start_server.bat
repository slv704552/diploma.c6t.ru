@echo off
setlocal

REM ====== ЗАПУСК OMNIROUTE ======
echo Starting OmniRoute...
start "OmniRoute" cmd /k omniroute

:wait_loop
curl -s http://localhost:20128/v1 >nul 2>&1
if errorlevel 1 (
   echo Waiting for OmniRoute...
   timeout /t 1 >nul
   goto wait_loop
)

REM ====== НАСТРОЙКИ ======
set "ANTHROPIC_AUTH_TOKEN=sk-23168a82085d432c-660cb7-756504eb"
set "ANTHROPIC_BASE_URL=http://localhost:20128/v1"
set "ANTHROPIC_MODEL=kr/claude-sonnet-4.5"
set "CLAUDE_CODE_DISABLE_EXPERIMENTAL_BETAS=1"

REM Опционально:
REM set TAVILY_API_KEY=your-tavily-key
REM set GITHUB_TOKEN=your-github-token

echo.
echo ====================================
echo AI Team Pro Web Server
echo ====================================
echo Web Interface: http://127.0.0.1:5000
echo API Endpoint: http://127.0.0.1:5000/api/status
echo ====================================
echo.

cd /d "%~dp0"
python backend\server.py

endlocal
pause
