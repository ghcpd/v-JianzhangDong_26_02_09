#!/usr/bin/env python
"""
Auto-test runner for this project.
Detects the virtual environment, installs/verifies dependencies, and runs all tests.
Logs all output to logs/test_run.log
"""

import os
import sys
import subprocess
import logging
import platform
from pathlib import Path
from datetime import datetime

# Get the project root directory
PROJECT_ROOT = Path(__file__).parent.absolute()
VENV_DIR = PROJECT_ROOT / ".venv"
LOGS_DIR = PROJECT_ROOT / "logs"
LOG_FILE = LOGS_DIR / "test_run.log"
TESTS_DIR = PROJECT_ROOT / "tests"
REQUIREMENTS_FILE = PROJECT_ROOT / "requirements.txt"

# Ensure logs directory exists
LOGS_DIR.mkdir(exist_ok=True)

# Configure logging to both file and console
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE, mode='a'),
        logging.StreamHandler(sys.stdout)
    ]
)
logger = logging.getLogger(__name__)


def log_environment_info():
    """Log environment and Python version information."""
    logger.info("=" * 70)
    logger.info("AUTO-TEST RUNNER STARTED")
    logger.info("=" * 70)
    logger.info(f"Timestamp: {datetime.now().isoformat()}")
    logger.info(f"Project Root: {PROJECT_ROOT}")
    logger.info(f"Virtual Environment: {VENV_DIR}")
    logger.info(f"Python Executable: {sys.executable}")
    logger.info(f"Python Version: {sys.version}")
    logger.info(f"Platform: {platform.platform()}")
    logger.info(f"PIP Version: {get_pip_version()}")
    logger.info("=" * 70)


def get_pip_version():
    """Get the pip version."""
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "--version"],
            capture_output=True,
            text=True,
            timeout=10
        )
        return result.stdout.strip()
    except Exception as e:
        logger.warning(f"Could not get pip version: {e}")
        return "Unknown"


def check_virtual_environment():
    """Check if virtual environment exists and is activated."""
    if not VENV_DIR.exists():
        logger.error(f"Virtual environment not found at {VENV_DIR}")
        logger.error("Please run 'python -m venv .venv' or 'setup.sh' to create it.")
        return False
    
    logger.info(f"Virtual environment found at {VENV_DIR}")
    return True


def verify_dependencies():
    """Verify that all dependencies are installed."""
    logger.info("Verifying dependencies...")
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "check"],
            capture_output=True,
            text=True,
            timeout=30
        )
        if result.returncode == 0:
            logger.info("All dependencies are properly installed.")
            return True
        else:
            logger.warning("Dependency check output:")
            logger.warning(result.stdout)
            return True  # Don't fail, just warn
    except Exception as e:
        logger.error(f"Error checking dependencies: {e}")
        return False


def install_requirements():
    """Install requirements from requirements.txt."""
    logger.info("Installing requirements from requirements.txt...")
    try:
        result = subprocess.run(
            [sys.executable, "-m", "pip", "install", "-r", str(REQUIREMENTS_FILE)],
            capture_output=True,
            text=True,
            timeout=300
        )
        if result.returncode == 0:
            logger.info("Requirements installed successfully.")
            return True
        else:
            logger.error("Error installing requirements:")
            logger.error(result.stderr)
            return False
    except Exception as e:
        logger.error(f"Error installing requirements: {e}")
        return False


def discover_test_files():
    """Discover all test files in the tests directory."""
    if not TESTS_DIR.exists():
        logger.warning(f"Tests directory not found at {TESTS_DIR}")
        return []
    
    test_files = sorted(TESTS_DIR.glob("*.py"))
    if not test_files:
        logger.warning(f"No test files found in {TESTS_DIR}")
        return []
    
    logger.info(f"Found {len(test_files)} test file(s):")
    for test_file in test_files:
        logger.info(f"  - {test_file.name}")
    
    return test_files


def run_test(test_file):
    """Run a single test file."""
    logger.info(f"\nRunning test: {test_file.name}")
    logger.info("-" * 70)
    
    try:
        # Set PYTHONPATH to include project root for module imports
        env = os.environ.copy()
        pythonpath = env.get("PYTHONPATH", "")
        env["PYTHONPATH"] = f"{str(PROJECT_ROOT)}{os.pathsep}{pythonpath}" if pythonpath else str(PROJECT_ROOT)
        
        result = subprocess.run(
            [sys.executable, str(test_file)],
            capture_output=True,
            text=True,
            timeout=60,
            cwd=str(PROJECT_ROOT),
            env=env
        )
        
        # Log the test output
        if result.stdout:
            logger.info(f"STDOUT:\n{result.stdout}")
        if result.stderr:
            logger.info(f"STDERR:\n{result.stderr}")
        
        if result.returncode == 0:
            logger.info(f"[PASS] Test passed: {test_file.name}")
            return True
        else:
            logger.error(f"[FAIL] Test failed: {test_file.name} (exit code: {result.returncode})")
            return False
    except subprocess.TimeoutExpired:
        logger.error(f"[FAIL] Test timeout: {test_file.name} (exceeded 60 seconds)")
        return False
    except Exception as e:
        logger.error(f"[FAIL] Error running test: {test_file.name}: {e}")
        return False


def main():
    """Main test runner function."""
    try:
        # Log environment information
        log_environment_info()
        
        # Check virtual environment
        if not check_virtual_environment():
            logger.error("Virtual environment check failed. Exiting.")
            return 1
        
        # Install requirements
        if not install_requirements():
            logger.error("Failed to install requirements.")
            return 1
        
        # Verify dependencies
        if not verify_dependencies():
            logger.warning("Dependency verification had issues, but continuing.")
        
        # Discover and run tests
        test_files = discover_test_files()
        if not test_files:
            logger.error("No test files found to run.")
            return 1
        
        logger.info("\n" + "=" * 70)
        logger.info("RUNNING TESTS")
        logger.info("=" * 70)
        
        passed = 0
        failed = 0
        
        for test_file in test_files:
            if run_test(test_file):
                passed += 1
            else:
                failed += 1
        
        # Summary
        logger.info("\n" + "=" * 70)
        logger.info("TEST EXECUTION SUMMARY")
        logger.info("=" * 70)
        logger.info(f"Tests Passed: {passed}")
        logger.info(f"Tests Failed: {failed}")
        logger.info(f"Total Tests: {passed + failed}")
        logger.info(f"Success Rate: {(passed / (passed + failed) * 100) if (passed + failed) > 0 else 0:.1f}%")
        logger.info(f"Log File: {LOG_FILE}")
        logger.info("=" * 70)
        
        return 0 if failed == 0 else 1
    
    except Exception as e:
        logger.error(f"Unexpected error in main: {e}", exc_info=True)
        return 1
    finally:
        logger.info(f"Auto-test runner finished at {datetime.now().isoformat()}\n")


if __name__ == "__main__":
    sys.exit(main())
