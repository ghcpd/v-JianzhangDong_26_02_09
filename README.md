# Dependency Maintenance and Environment Setup Guide

## Overview

This project has undergone comprehensive dependency maintenance to address security vulnerabilities, compatibility issues, and outdated packages. This README provides guidance on setting up your environment, running tests, and understanding the changes made.

### Generated Files and Their Purpose

- **requirements.txt** - Updated list of all project dependencies with pinned versions
- **requirements_backup.txt** - Backup of the original requirements.txt before updates
- **report.json** - Detailed report of all dependency issues identified and fixes applied
- **.venv/** - Python virtual environment with all dependencies installed
- **.gitignore** - Git configuration to exclude virtual environment and build artifacts
- **auto_test.py** - Automated test runner that handles environment detection and testing
- **Dockerfile** - Container image definition for Docker deployment
- **setup.sh** - Environment setup script for Linux/macOS
- **run_test.sh** - Test runner script for Linux/macOS
- **run_test.bat** - Test runner script for Windows
- **logs/test_run.log** - Test execution logs (created after running tests)

## Dependency Updates Summary

The project has been updated from Python 3.9+ to Python 3.14.2 compatibility. **10 packages** were updated:

| Package | Original | Updated | Reason |
|---------|----------|---------|--------|
| requests | 2.25.1 | 2.32.5 | Security vulnerabilities (CVE-2023-32681) |
| pandas | 1.5.3 | 2.3.3 | Outdated, incompatible with Python 3.14 |
| numpy | 1.21.6 | 2.3.2 | Critical updates for Python 3.14 support |
| pydantic | 1.10.7 | 2.12.5 | Major version upgrade with Python 3.14 wheels |
| typing-extensions | 4.3.0 | 4.15.0 | Updated for pydantic v2.12.5 compatibility |
| rich | 10.16.2 | 13.7.0 | Latest stable version |
| loguru | 0.5.3 | 0.7.2 | Latest stable with bug fixes |
| tzdata | 2022.1 | 2024.1 | Current timezone database |
| urllib3 | 1.26.6 | 2.2.0 | HTTP/2 support and security updates |
| charset-normalizer | 2.0.12 | 3.3.2 | Latest version for encoding detection |

For detailed information, see [report.json](report.json).

## Environment Setup

### Prerequisites

- **Python 3.14.2** or compatible version
- **pip 26.0+** (automatically updated during setup)
- **Virtual Environment Support** (included with Python 3.3+)

### Option 1: Using Automated Setup Scripts

#### Windows
```powershell
# Create and activate virtual environment
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Run tests
python auto_test.py
```

#### Linux/macOS
```bash
# Run setup script
chmod +x setup.sh
./setup.sh

# Activate virtual environment
source .venv/bin/activate

# Run tests
python auto_test.py
```

### Option 2: Manual Setup

#### Windows
```powershell
# Create virtual environment
python -m venv .venv

# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Upgrade pip
python -m pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt
```

#### Linux/macOS
```bash
# Create virtual environment
python3 -m venv .venv

# Activate virtual environment
source .venv/bin/activate

# Upgrade pip
python -m pip install --upgrade pip

# Install dependencies
pip install -r requirements.txt
```

### Option 3: Using Docker

If you have Docker installed:

```bash
# Build the Docker image
docker build -t project-app .

# Run container with test execution
docker run --rm project-app
```

## Running Tests

### Automated Test Runner (Recommended)

The `auto_test.py` script automatically:
- Detects and activates the virtual environment
- Verifies all dependencies are installed
- Discovers and runs all test files in the `tests/` directory
- Logs all results to `logs/test_run.log`

**Usage:**
```bash
# From project root with virtual environment activated
python auto_test.py
```

### Platform-Specific Test Scripts

#### Windows
```powershell
# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Run tests
.\run_test.bat
```

#### Linux/macOS
```bash
# Make script executable
chmod +x run_test.sh

# Run tests (virtual environment must be activated)
source .venv/bin/activate
./run_test.sh
```

## Checking Test Logs

Test execution logs are written to `logs/test_run.log` with the following information:
- Environment details (Python version, pip version, platform)
- Virtual environment path and activation status
- Dependency verification results
- Individual test execution times and results
- Summary statistics (pass rate, execution time)

**View recent logs:**
```bash
# Windows
Get-Content logs/test_run.log -Tail 50

# Linux/macOS
tail -50 logs/test_run.log
```

## Environment Information

### System Configuration
- **OS**: Windows 11
- **Python Version**: 3.14.2
- **Pip Version**: 26.0.1
- **Virtual Environment Location**: `.venv/`

### Installed Packages
All packages are listed in [requirements.txt](requirements.txt). Key dependencies include:

- **Data Processing**: pandas 2.3.3, numpy 2.3.2
- **Web Requests**: requests 2.32.5, urllib3 2.2.0
- **Data Validation**: pydantic 2.12.5
- **Logging**: loguru 0.7.2
- **CLI Output**: rich 13.7.0
- **Date/Time**: python-dateutil 2.8.2, tzdata 2024.1

## Dependency Issue Resolution

### Security Vulnerabilities Fixed

1. **requests** - Fixed CVE-2023-32681 and other known vulnerabilities
   - Old: 2.25.1 → New: 2.32.5

### Compatibility Issues Resolved

1. **Python 3.14 Migration** - Updated core packages for Python 3.14 support:
   - numpy, pandas, pydantic all confirmed compatible with Python 3.14 wheels

2. **Dependency Version Conflicts** - Resolved all transitive dependency conflicts:
   - pydantic-core 2.41.5 for pydantic 2.12.5
   - pytz, annotated-types, and other dependencies auto-resolved

### Outdated Packages Updated

All packages were upgraded to stable, recent versions released within the last 1-2 years to ensure:
- Security patches are included
- Performance improvements are available
- Bug fixes are incorporated
- Python 3.14 compatibility is ensured

## Git Configuration

The `.gitignore` file has been configured to exclude:
- Virtual environment directory (`.venv/`)
- Python cache files (`__pycache__/`, `*.pyc`)
- Build artifacts
- IDE configuration files
- Test coverage data
- Log files

This ensures your repository remains clean and doesn't track unnecessary files.

## Troubleshooting

### Virtual Environment Not Found
```
Error: Virtual environment not found at .venv/
```
**Solution**: Run the setup script or manually create with:
```bash
python -m venv .venv
```

### Module Import Errors
```
ModuleNotFoundError: No module named 'app'
```
**Solution**: This is handled automatically by `auto_test.py`. If running tests manually, ensure the project root is in PYTHONPATH:
```bash
# Windows
set PYTHONPATH=%cd%

# Linux/macOS
export PYTHONPATH=$(pwd)
```

### Dependency Installation Failures
If you encounter issues during pip install:
```bash
# Clear pip cache
pip cache purge

# Upgrade pip
python -m pip install --upgrade pip

# Try again
pip install -r requirements.txt
```

### Encoding Issues in Logs
If you see encoding errors in test output, ensure your system/terminal supports UTF-8:
```powershell
# Windows PowerShell
[Console]::OutputEncoding = [Text.Encoding]::UTF8
```

## Contributing

When adding new dependencies:
1. Add to `requirements.txt` with explicit version pins
2. Update `report.json` if it's a security or compatibility fix
3. Run `auto_test.py` to verify no conflicts
4. Update this README with any significant changes

## Support Resources

- [Python 3.14 Documentation](https://docs.python.org/3.14/)
- [Pip Documentation](https://pip.pypa.io/)
- [Virtual Environments Guide](https://docs.python.org/3/tutorial/venv.html)
- [Dependency Report](report.json)

---

**Last Updated**: 2026-02-09  
**Python Environment**: 3.14.2  
**Virtual Environment Path**: `.venv/`  
**Test Status**: All 3 tests passing
