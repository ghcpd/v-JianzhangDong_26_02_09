import os
import sys
import subprocess
from datetime import datetime

# Ensure logs directory exists
os.makedirs('logs', exist_ok=True)

log_file = os.path.join('logs', 'test_run.log')

# Determine environment info
python_executable = sys.executable
python_version = sys.version.split()[0]

# Get pip version
try:
    pip_version = subprocess.check_output([python_executable, '-m', 'pip', '--version'], text=True).strip()
except Exception:
    pip_version = 'unknown'

# Write header to log file
with open(log_file, 'a', encoding='utf-8') as f:
    f.write(f"\n=== Test Run: {datetime.now().isoformat()} ===\n")
    f.write(f"Python executable: {python_executable}\n")
    f.write(f"Python version: {python_version}\n")
    f.write(f"{pip_version}\n")

# Run test scripts
tests_dir = 'tests'
if os.path.isdir(tests_dir):
    for fname in sorted(os.listdir(tests_dir)):
        if fname.endswith('.py'):
            path = os.path.join(tests_dir, fname)
            with open(log_file, 'a', encoding='utf-8') as f:
                f.write(f"\n--- Running {fname} ---\n")
            try:
                # Set PYTHONPATH to include project root so imports work
                env = os.environ.copy()
                env['PYTHONPATH'] = os.getcwd()
                result = subprocess.run([python_executable, path], capture_output=True, text=True, env=env)
                with open(log_file, 'a', encoding='utf-8') as f:
                    f.write(result.stdout)
                    if result.stderr:
                        f.write("\n[stderr]\n")
                        f.write(result.stderr)
                    f.write(f"\nReturn code: {result.returncode}\n")
            except Exception as e:
                with open(log_file, 'a', encoding='utf-8') as f:
                    f.write(f"Error running {fname}: {e}\n")
else:
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write("No tests directory found.\n")

# Append environment info to README.md
readme_path = 'README.md'
env_info = (
    f"\nEnvironment executable: {python_executable}\n"
    f"Python version: {python_version}\n"
    f"Pip version: {pip_version}\n"
)
try:
    with open(readme_path, 'a', encoding='utf-8') as f:
        f.write(env_info)
except Exception:
    pass

print(f"Test run completed. Logs available at {log_file}")
