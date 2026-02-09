# Project Setup and Testing

## Generated Files

- `requirements_backup.txt`: Backup of original dependencies.
- `requirements.txt`: Updated and pinned dependencies.
- `report.json`: Details of dependency updates.
- `Dockerfile`: Docker configuration to build and run the application.
- `setup.sh`: Script for setting up environment on Linux/macOS.
- `run_test.sh`: Script to run tests on Linux/macOS.
- `run_test.bat`: Script to run tests on Windows.
- `.gitignore`: Updated to exclude `.venv/` and logs.
- `auto_test.py`: Script to automatically run tests and log results.
- `logs/test_run.log`: Generated after running tests to store outputs.

## Environment Setup

1. **Linux/macOS**
   ```bash
   chmod +x setup.sh run_test.sh
   ./setup.sh
   ```
2. **Windows**
   ```powershell
   ./setup.sh
   ```

This will create a virtual environment in `.venv/` and install all dependencies.

## Running Tests

- **Linux/macOS**: `./run_test.sh`
- **Windows**: `run_test.bat`

These scripts will activate the virtual environment and execute all tests via `auto_test.py`.

## Using `auto_test.py`

This script discovers and runs all Python files in the `tests/` directory, logs outputs to `logs/test_run.log`, and appends environment details to this `README.md`.

## Logs

Check `logs/test_run.log` for detailed test outputs and results.

Environment: D:\projects\v-JianzhangDong_26_02_09\vscModelA-oswe-omai-d36-mix1-s35-0207\v-JianzhangDong_26_02_09\.venv
Path: D:\projects\v-JianzhangDong_26_02_09\vscModelA-oswe-omai-d36-mix1-s35-0207\v-JianzhangDong_26_02_09
Python version: 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)]
Pip version: pip 26.0.1 from D:\projects\v-JianzhangDong_26_02_09\vscModelA-oswe-omai-d36-mix1-s35-0207\v-JianzhangDong_26_02_09\.venv\Lib\site-packages\pip (python 3.14)

Environment: D:\projects\v-JianzhangDong_26_02_09\vscModelA-oswe-omai-d36-mix1-s35-0207\v-JianzhangDong_26_02_09\.venv
Path: D:\projects\v-JianzhangDong_26_02_09\vscModelA-oswe-omai-d36-mix1-s35-0207\v-JianzhangDong_26_02_09
Python version: 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)]
Pip version: pip 26.0.1 from D:\projects\v-JianzhangDong_26_02_09\vscModelA-oswe-omai-d36-mix1-s35-0207\v-JianzhangDong_26_02_09\.venv\Lib\site-packages\pip (python 3.14)

Environment: D:\projects\v-JianzhangDong_26_02_09\vscModelA-oswe-omai-d36-mix1-s35-0207\v-JianzhangDong_26_02_09\.venv
Path: D:\projects\v-JianzhangDong_26_02_09\vscModelA-oswe-omai-d36-mix1-s35-0207\v-JianzhangDong_26_02_09
Python version: 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)]
Pip version: pip 26.0.1 from D:\projects\v-JianzhangDong_26_02_09\vscModelA-oswe-omai-d36-mix1-s35-0207\v-JianzhangDong_26_02_09\.venv\Lib\site-packages\pip (python 3.14)

Environment: D:\projects\v-JianzhangDong_26_02_09\vscModelA-oswe-omai-d36-mix1-s35-0207\v-JianzhangDong_26_02_09\.venv
Path: D:\projects\v-JianzhangDong_26_02_09\vscModelA-oswe-omai-d36-mix1-s35-0207\v-JianzhangDong_26_02_09
Python version: 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)]
Pip version: pip 26.0.1 from D:\projects\v-JianzhangDong_26_02_09\vscModelA-oswe-omai-d36-mix1-s35-0207\v-JianzhangDong_26_02_09\.venv\Lib\site-packages\pip (python 3.14)

Environment: D:\projects\v-JianzhangDong_26_02_09\vscModelA-oswe-omai-d36-mix1-s35-0207\v-JianzhangDong_26_02_09\.venv
Path: D:\projects\v-JianzhangDong_26_02_09\vscModelA-oswe-omai-d36-mix1-s35-0207\v-JianzhangDong_26_02_09
Python version: 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)]
Pip version: pip 26.0.1 from D:\projects\v-JianzhangDong_26_02_09\vscModelA-oswe-omai-d36-mix1-s35-0207\v-JianzhangDong_26_02_09\.venv\Lib\site-packages\pip (python 3.14)

Environment: D:\projects\v-JianzhangDong_26_02_09\vscModelA-oswe-omai-d36-mix1-s35-0207\v-JianzhangDong_26_02_09\.venv
Path: D:\projects\v-JianzhangDong_26_02_09\vscModelA-oswe-omai-d36-mix1-s35-0207\v-JianzhangDong_26_02_09
Python version: 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)]
Pip version: pip 26.0.1 from D:\projects\v-JianzhangDong_26_02_09\vscModelA-oswe-omai-d36-mix1-s35-0207\v-JianzhangDong_26_02_09\.venv\Lib\site-packages\pip (python 3.14)

Environment: D:\projects\v-JianzhangDong_26_02_09\vscModelA-oswe-omai-d36-mix1-s35-0207\v-JianzhangDong_26_02_09\.venv
Path: D:\projects\v-JianzhangDong_26_02_09\vscModelA-oswe-omai-d36-mix1-s35-0207\v-JianzhangDong_26_02_09
Python version: 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)]
Pip version: pip 26.0.1 from D:\projects\v-JianzhangDong_26_02_09\vscModelA-oswe-omai-d36-mix1-s35-0207\v-JianzhangDong_26_02_09\.venv\Lib\site-packages\pip (python 3.14)
