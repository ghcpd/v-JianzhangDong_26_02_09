@echo off
REM Ensure virtual environment exists
if not exist ".venv\Scripts\activate.bat" (
    echo .venv not found. Run setup.bat or create environment first.
    exit /b 1
)

REM Activate virtual environment
call .venv\Scripts\activate.bat

REM Run auto_test.py
python auto_test.py
