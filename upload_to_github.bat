@echo off
echo ========================================
echo   GitHub Upload - Quick Start
echo ========================================
echo.

echo Step 1: Checking Git installation...
git --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Git is not installed!
    echo Download from: https://git-scm.com/downloads
    pause
    exit /b
)
echo Git is installed!
echo.

echo Step 2: Initializing repository...
git init
echo.

echo Step 3: Adding files...
git add .
echo.

echo Step 4: Creating commit...
git commit -m "Initial commit: Fraud Detection System v2.0"
echo.

echo ========================================
echo   Next Steps:
echo ========================================
echo.
echo 1. Create repository on GitHub:
echo    https://github.com/new
echo.
echo 2. Run these commands:
echo    git remote add origin https://github.com/YOUR_USERNAME/fraud-detection-system.git
echo    git branch -M main
echo    git push -u origin main
echo.
echo 3. Enter your GitHub credentials when prompted
echo    (Use Personal Access Token as password)
echo.
echo ========================================
echo.
pause
