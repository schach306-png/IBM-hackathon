@echo off
echo ========================================
echo Git Setup and Push Script
echo ========================================
echo.

REM Check if Git is installed
where git >nul 2>nul
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Git is not found in PATH!
    echo.
    echo Please do ONE of the following:
    echo 1. Close this window and restart PowerShell/Command Prompt
    echo 2. Or add Git to PATH manually:
    echo    - Right-click "This PC" ^> Properties ^> Advanced System Settings
    echo    - Click "Environment Variables"
    echo    - Under "System variables", find "Path" and click "Edit"
    echo    - Click "New" and add: C:\Program Files\Git\cmd
    echo    - Click OK and restart terminal
    echo.
    echo 3. Or run Git Bash instead (search for "Git Bash" in Start menu)
    echo.
    pause
    exit /b 1
)

echo [OK] Git is installed!
echo.

REM Configure Git
echo Configuring Git...
echo Please enter your name (for Git commits):
set /p GIT_NAME="Name: "
echo.
echo Please enter your email (for Git commits):
set /p GIT_EMAIL="Email: "
echo.

git config --global user.name "%GIT_NAME%"
git config --global user.email "%GIT_EMAIL%"

echo [OK] Git configured!
echo.

REM Initialize repository
echo Initializing Git repository...
git init
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Failed to initialize repository
    pause
    exit /b 1
)
echo [OK] Repository initialized!
echo.

REM Add remote
echo Adding remote repository...
git remote remove origin 2>nul
git remote add origin https://github.com/schach306-png/IBM-hackathon.git
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Failed to add remote
    pause
    exit /b 1
)
echo [OK] Remote added!
echo.

REM Add all files
echo Adding all files...
git add .
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Failed to add files
    pause
    exit /b 1
)
echo [OK] Files added!
echo.

REM Commit
echo Creating commit...
git commit -m "Initial commit: Legacy Code Modernization Tool - Complete PoC with Wine Red Dashboard"
if %ERRORLEVEL% NEQ 0 (
    echo [ERROR] Failed to commit
    pause
    exit /b 1
)
echo [OK] Commit created!
echo.

REM Push
echo Pushing to GitHub...
echo.
echo IMPORTANT: When prompted for credentials:
echo - Username: your GitHub username
echo - Password: Use a Personal Access Token (NOT your password!)
echo.
echo To get a token:
echo 1. Go to: https://github.com/settings/tokens
echo 2. Click "Generate new token" ^> "Generate new token (classic)"
echo 3. Give it a name like "IBM Hackathon"
echo 4. Select "repo" checkbox
echo 5. Click "Generate token"
echo 6. Copy the token and paste it as password
echo.
pause

git branch -M main
git push -u origin main

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ========================================
    echo SUCCESS! Code pushed to GitHub!
    echo ========================================
    echo.
    echo Repository: https://github.com/schach306-png/IBM-hackathon
    echo.
    echo Your project is now live on GitHub!
    echo.
) else (
    echo.
    echo ========================================
    echo Push failed!
    echo ========================================
    echo.
    echo Common issues:
    echo 1. Wrong credentials - Use Personal Access Token, not password
    echo 2. No internet connection
    echo 3. Repository doesn't exist or no access
    echo.
    echo Try again or upload manually via GitHub web interface
    echo.
)

pause

@REM Made with Bob
