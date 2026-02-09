import os
import sys
import subprocess
from datetime import datetime

# Ensure logs directory
os.makedirs('logs', exist_ok=True)
log_file = os.path.abspath('logs/test_run.log')

python_version = sys.version.replace('\n', ' ')

# Get pip version
try:
    pip_version = subprocess.check_output([sys.executable, '-m', 'pip', '--version'], text=True).strip()
except Exception as e:
    pip_version = f"Error getting pip version: {e}"

# Add project root to path for imports
sys.path.insert(0, os.path.abspath('.'))

# Run test scripts
with open(log_file, 'w') as lf:
    lf.write(f"Test run at {datetime.now()}\n")
    lf.write(f"Python version: {python_version}\n")
    lf.write(f"Pip version: {pip_version}\n")
    lf.write("\n")
    
    tests_dir = os.path.join(os.path.dirname(__file__), 'tests')
    if os.path.isdir(tests_dir):
        for fname in sorted(os.listdir(tests_dir)):
            if fname.endswith('.py'):
                lf.write(f"Running {fname}\n")
                file_path = os.path.join(tests_dir, fname)
                try:
                    result = subprocess.run([sys.executable, file_path], capture_output=True, text=True, cwd=os.getcwd(), env={**os.environ, 'PYTHONPATH': os.getcwd()})
                    lf.write(result.stdout + '\n')
                    if result.stderr:
                        lf.write('ERROR:\n' + result.stderr + '\n')
                except Exception as e:
                    lf.write(f"Failed to run {fname}: {e}\n")
                lf.write("\n")
    else:
        lf.write("No tests directory found.\n")

# Append environment details to README.md
readme_path = os.path.abspath('README.md')
with open(readme_path, 'a') as rm:
    rm.write(f"\nEnvironment: {os.environ.get('VIRTUAL_ENV', '')}\n")
    rm.write(f"Path: {os.getcwd()}\n")
    rm.write(f"Python version: {python_version}\n")
    rm.write(f"Pip version: {pip_version}\n")

print(f"Test run complete. Logs written to {log_file}")
