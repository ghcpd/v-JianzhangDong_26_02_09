@echo off
REM Test script for Windows
REM This script runs all test files in the tests\ directory

setlocal enabledelayedexpansion

echo ======================================
echo Running Test Suite
echo ======================================

REM Create logs directory if it doesn't exist
if not exist "logs" mkdir logs

REM Check if virtual environment exists
if not exist ".venv" (
    echo Error: Virtual environment not found. Please run setup.bat first.
    exit /b 1
)

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Print environment info
echo Python executable: !python!
python --version
python -m pip --version
echo.

REM Run test scripts
echo Executing test scripts...
for %%f in (tests\*.py) do (
    if exist "%%f" (
        echo Running %%f...
        python "%%f"
    )
)

echo ======================================
echo Test execution complete!
echo ======================================
endlocal
