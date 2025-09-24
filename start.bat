@echo off
REM Script untuk menjalankan SLR Bot di Windows server

echo Starting SLR Bot...

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed. Please install Python 3.9 or higher.
    pause
    exit /b 1
)

REM Check if virtual environment exists
if not exist "venv" (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

REM Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM Download NLTK data
echo Downloading NLTK data...
python -c "import nltk; nltk.download('punkt'); nltk.download('stopwords')"

REM Create necessary directories
if not exist "uploads" mkdir uploads
if not exist "results" mkdir results

REM Set environment variables
set FLASK_ENV=production
set FLASK_APP=app.py

REM Run the application
echo Starting SLR Bot server...
python run_server.py

pause
