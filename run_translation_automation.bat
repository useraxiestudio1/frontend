@echo off
REM Axie Studio Translation Automation Runner (Batch)
REM =================================================
REM Simple batch file to run translation automation

setlocal

REM Configuration
set EMBEDDED_PYTHON=C:\Users\mist24lk\Downloads\python-3.13.7-embed-amd64\python.exe
set NODE_JS=C:\Users\mist24lk\Downloads\node-v22.18.0-win-x64\node.exe
set SCRIPT_DIR=%~dp0
set AUTOMATION_SCRIPT=%SCRIPT_DIR%translation_automation.py

echo.
echo 🌐 Axie Studio Translation Automation
echo =====================================

REM Check if help is requested
if "%1"=="--help" goto :help
if "%1"=="-h" goto :help
if "%1"=="/?" goto :help

REM Check dependencies
echo 🔍 Checking dependencies...

if not exist "%EMBEDDED_PYTHON%" (
    echo ❌ Python not found: %EMBEDDED_PYTHON%
    goto :error
)
echo   ✅ Python found

if not exist "%NODE_JS%" (
    echo ❌ Node.js not found: %NODE_JS%
    goto :error
)
echo   ✅ Node.js found

if not exist "%AUTOMATION_SCRIPT%" (
    echo ❌ Automation script not found: %AUTOMATION_SCRIPT%
    goto :error
)
echo   ✅ Automation script found

REM Check frontend source
set FRONTEND_SRC=%SCRIPT_DIR%src\frontend\src
if not exist "%FRONTEND_SRC%" (
    echo ❌ Frontend source not found: %FRONTEND_SRC%
    goto :error
)
echo   ✅ Frontend source found

echo.
echo 🚀 Starting Translation Automation...
echo.

REM Change to script directory
cd /d "%SCRIPT_DIR%"

REM Run the automation
"%EMBEDDED_PYTHON%" "%AUTOMATION_SCRIPT%"

if %ERRORLEVEL% equ 0 (
    echo.
    echo ✅ Translation automation completed successfully!
    
    REM Check if report was generated
    if exist "%SCRIPT_DIR%translation_report.md" (
        echo.
        echo 📄 Report generated: translation_report.md
        echo    You can view it with: notepad "%SCRIPT_DIR%translation_report.md"
    )
    
    echo.
    echo 💡 To run with PowerShell for more options:
    echo    powershell -ExecutionPolicy Bypass -File "%SCRIPT_DIR%run_translation_automation.ps1"
) else (
    echo.
    echo ❌ Translation automation failed with exit code: %ERRORLEVEL%
    goto :error
)

echo.
echo 🎉 Done!
goto :end

:help
echo.
echo 🔧 Axie Studio Translation Automation
echo =====================================
echo.
echo Usage:
echo   run_translation_automation.bat [OPTIONS]
echo.
echo Options:
echo   --help, -h, /?     Show this help message
echo.
echo Examples:
echo   run_translation_automation.bat
echo.
echo For advanced options, use the PowerShell script:
echo   powershell -ExecutionPolicy Bypass -File run_translation_automation.ps1 -Help
echo.
goto :end

:error
echo.
echo ❌ Translation automation failed!
echo 💡 For help, run: run_translation_automation.bat --help
pause
exit /b 1

:end
pause
exit /b 0
