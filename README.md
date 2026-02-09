# Project README

This project is a Python application with automated dependency management, security updates, and testing.

## Project Structure

- `app/`: Main application modules
  - `fetcher.py`: Data fetching functionality
  - `analyzer.py`: Data analysis functionality
  - `models.py`: Data models using Pydantic
  - `main.py`: Main application entry point
  - `output.py`: Output handling
- `tests/`: Test cases
  - `case_1.py`: Tests data fetching
  - `case_2.py`: Tests data analysis
  - `case_3.py`: Tests data models
- `requirements.txt`: Project dependencies (updated and pinned)
- `requirements_backup.txt`: Backup of original requirements
- `report.json`: Security audit report with update recommendations
- `auto_test.py`: Automated test runner script
- `logs/test_run.log`: Test execution logs
- `.gitignore`: Git ignore rules
- `Dockerfile`: Docker container configuration
- `setup.sh` / `setup.bat`: Environment setup scripts
- `run_test.sh` / `run_test.bat`: Test execution scripts

## Environment Setup

### Prerequisites
- Python 3.14.2 or compatible version
- pip 25.3

### Quick Setup

#### Windows
```batch
setup.bat
```

#### Linux/macOS
```bash
chmod +x setup.sh
./setup.sh
```

This will create a virtual environment in `.venv/` and install all dependencies.

### Manual Setup
```bash
# Create virtual environment
python -m venv .venv

# Activate environment
# Windows:
.venv\Scripts\activate
# Linux/macOS:
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

## Running Tests

### Automated Testing
The project includes an automated test runner that executes all test cases and logs results.

#### Windows
```batch
run_test.bat
```

#### Linux/macOS
```bash
chmod +x run_test.sh
./run_test.sh
```

### Manual Testing
```bash
# Activate environment first
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/macOS

# Run tests
python auto_test.py
```

Test results are written to `logs/test_run.log`.

## Docker

Build and run the application in a Docker container:

```bash
# Build the image
docker build -t my-python-app .

# Run the container
docker run my-python-app
```

## Dependencies

The project dependencies have been updated to the latest secure versions compatible with Python 3.14:

- requests==2.32.5
- pandas==3.0.0
- numpy==2.4.2
- pydantic==2.12.5
- And more (see requirements.txt)

A security audit was performed, and all known vulnerabilities have been addressed. See `report.json` for details.

## Environment Information
- Environment Name: .venv
- Python Version: 3.14.2
- Pip Version: 25.3

## Environment Information
- Environment Name: .venv
- Environment Path: D:\projects\v-JianzhangDong_26_02_09\grok-fast\v-JianzhangDong_26_02_09\.venv
- Python Version: 3.14.2
- Pip Version: pip 25.3 from D:\projects\v-JianzhangDong_26_02_09\grok-fast\v-JianzhangDong_26_02_09\.venv\Lib\site-packages\pip (python 3.14)
