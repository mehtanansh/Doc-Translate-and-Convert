@echo off
REM Backend setup script for IndicDocSummarizer (Windows)

echo.
echo =========================================
echo IndicDocSummarizer - Backend Setup
echo =========================================
echo.

REM Check Python version
echo Checking Python installation...
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found. Please install Python 3.8 or higher.
    pause
    exit /b 1
)

for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
echo OK: Python %PYTHON_VERSION% found
echo.

REM Check Tesseract installation
echo Checking Tesseract installation...
where tesseract >nul 2>&1
if errorlevel 1 (
    echo WARNING: Tesseract not found.
    echo.
    echo Please install Tesseract from:
    echo   https://github.com/UB-Mannheim/tesseract/wiki
    echo.
    set /p CONTINUE="Continue anyway? (y/n): "
    if /i not "!CONTINUE!"=="y" exit /b 1
) else (
    echo OK: Tesseract found
)
echo.

REM Create virtual environment
echo Creating virtual environment...
if not exist "venv" (
    python -m venv venv
    echo OK: Virtual environment created
) else (
    echo OK: Virtual environment already exists
)
echo.

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat
echo OK: Virtual environment activated
echo.

REM Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip --quiet
echo OK: pip upgraded
echo.

REM Install requirements
echo Installing Python dependencies...
echo (This may take 5-15 minutes on first installation)
pip install -r requirements.txt
if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)
echo OK: Dependencies installed
echo.

REM Done
echo.
echo =========================================
echo OK: Backend setup complete!
echo =========================================
echo.
echo Next steps:
echo 1. Run the backend server:
echo    uvicorn main:app --reload
echo.
echo 2. Open API documentation:
echo    http://localhost:8000/docs
echo.
echo 3. Test the API:
echo    curl http://localhost:8000/health
echo.
pause
