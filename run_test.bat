@echo off

REM Test runner script for Windows
REM This script activates the virtual environment and runs the automated tests

echo Running automated tests...

REM Check if virtual environment exists
if not exist ".venv" (
    echo Virtual environment not found. Please run setup.bat first.
    exit /b 1
)

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Run the automated test script
python auto_test.py

echo Test run complete. Check logs\test_run.log for results.

pause