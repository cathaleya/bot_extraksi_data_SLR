@echo off
REM Script untuk push bot SLR ke GitHub

echo ========================================
echo    SLR Bot - Push to GitHub
echo ========================================
echo.

REM Check if Git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Git is not installed!
    echo Please download and install Git from: https://git-scm.com/download/win
    echo Then restart this script.
    pause
    exit /b 1
)

echo Git is installed. Proceeding...
echo.

REM Get repository URL from user
set /p REPO_URL="Enter your GitHub repository URL (e.g., https://github.com/username/repo-name.git): "

if "%REPO_URL%"=="" (
    echo ERROR: Repository URL is required!
    pause
    exit /b 1
)

echo.
echo Repository URL: %REPO_URL%
echo.

REM Initialize git repository
echo Initializing git repository...
git init

REM Add all files
echo Adding files to git...
git add .

REM Commit
echo Committing files...
git commit -m "Initial commit: SLR Bot untuk ekstraksi data PRISMA 2020"

REM Add remote origin
echo Adding remote origin...
git remote add origin %REPO_URL%

REM Push to GitHub
echo Pushing to GitHub...
git branch -M main
git push -u origin main

if errorlevel 1 (
    echo.
    echo ERROR: Push failed!
    echo Please check:
    echo 1. Repository URL is correct
    echo 2. You have access to the repository
    echo 3. Internet connection is stable
    echo.
    echo You can also push manually using:
    echo git push -u origin main
) else (
    echo.
    echo ========================================
    echo    SUCCESS! Bot SLR pushed to GitHub
    echo ========================================
    echo.
    echo Your repository is now available at:
    echo %REPO_URL%
    echo.
    echo Bot SLR features:
    echo - Upload CSV, TXT, RIS, PDF files
    echo - PRISMA 2020 filtering
    echo - Keyword-based extraction
    echo - Download results as CSV
    echo - Modern web interface
    echo.
)

pause
