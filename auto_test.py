#!/usr/bin/env python3
import subprocess
import sys
import os
from pathlib import Path

def run_test(test_file, script_dir):
    """Run a single test file and return the result."""
    env = os.environ.copy()
    env['PYTHONPATH'] = str(script_dir)
    try:
        result = subprocess.run([
            sys.executable, test_file
        ], capture_output=True, text=True, timeout=30, cwd=script_dir, env=env)
        return result.returncode == 0, result.stdout, result.stderr
    except subprocess.TimeoutExpired:
        return False, "", "Test timed out"
    except Exception as e:
        return False, "", str(e)

def main():
    # Get the directory of this script
    script_dir = Path(__file__).parent
    tests_dir = script_dir / "tests"
    logs_dir = script_dir / "logs"
    log_file = logs_dir / "test_run.log"

    # Ensure logs directory exists
    logs_dir.mkdir(exist_ok=True)

    # Get Python and pip versions
    python_version = sys.version
    try:
        pip_version = subprocess.run([
            sys.executable, "-m", "pip", "--version"
        ], capture_output=True, text=True).stdout.strip()
    except:
        pip_version = "Unknown"

    # Environment name and path
    env_name = ".venv"
    env_path = (script_dir / ".venv").absolute()

    # Run all test files
    test_results = []
    for test_file in sorted(tests_dir.glob("case_*.py")):
        success, stdout, stderr = run_test(str(test_file), script_dir)
        test_results.append((test_file.name, success, stdout, stderr))

    # Write to log file
    with open(log_file, 'w') as f:
        f.write("Test Run Results\n")
        f.write("=" * 50 + "\n")
        f.write(f"Environment: {env_name}\n")
        f.write(f"Path: {env_path}\n")
        f.write(f"Python Version: {python_version}\n")
        f.write(f"Pip Version: {pip_version}\n")
        f.write("\n")

        all_passed = True
        for test_name, success, stdout, stderr in test_results:
            f.write(f"Test: {test_name}\n")
            f.write(f"Status: {'PASSED' if success else 'FAILED'}\n")
            if stdout:
                f.write(f"Output:\n{stdout}\n")
            if stderr:
                f.write(f"Errors:\n{stderr}\n")
            f.write("-" * 30 + "\n")
            if not success:
                all_passed = False

        f.write(f"\nOverall: {'ALL TESTS PASSED' if all_passed else 'SOME TESTS FAILED'}\n")

    # Append to README.md
    readme_file = script_dir / "README.md"
    if readme_file.exists():
        with open(readme_file, 'a') as f:
            f.write("\n## Environment Information\n")
            f.write(f"- Environment Name: {env_name}\n")
            f.write(f"- Environment Path: {env_path}\n")
            f.write(f"- Python Version: {python_version.split()[0]}\n")
            f.write(f"- Pip Version: {pip_version}\n")
    else:
        with open(readme_file, 'w') as f:
            f.write("# Project README\n\n")
            f.write("## Environment Information\n")
            f.write(f"- Environment Name: {env_name}\n")
            f.write(f"- Environment Path: {env_path}\n")
            f.write(f"- Python Version: {python_version.split()[0]}\n")
            f.write(f"- Pip Version: {pip_version}\n")

    print(f"Tests completed. Results written to {log_file}")

if __name__ == "__main__":
    main()