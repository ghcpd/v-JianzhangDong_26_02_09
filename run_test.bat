@echo off
REM Activate virtual environment
.venv\Scripts\activate

REM Ensure logs dir
if not exist logs mkdir logs

REM Run tests
python auto_test.py
