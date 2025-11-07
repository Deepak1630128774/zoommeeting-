@echo off
echo ========================================
echo   AI Meeting Summarizer - Quick Start
echo ========================================
echo.

REM Check if virtual environment exists
if not exist "venv\" (
    echo Creating virtual environment...
    python -m venv venv
    echo.
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo.

REM Install/update requirements
echo Installing dependencies...
pip install -r requirements.txt --quiet
echo.

REM Check Ollama
echo Checking Ollama status...
curl -s http://localhost:11434/api/tags >nul 2>&1
if %errorlevel% neq 0 (
    echo [WARNING] Ollama is not running!
    echo Please start Ollama in another terminal:
    echo   ollama serve
    echo.
    echo Then pull the model:
    echo   ollama pull llama3
    echo.
    pause
)

REM Run Streamlit
echo ========================================
echo Starting AI Meeting Summarizer...
echo ========================================
echo.
streamlit run app.py

pause
