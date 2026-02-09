FROM python:3.14-slim

# Set working directory
WORKDIR /app

# Copy requirement files
COPY requirements.txt ./

# Create virtual environment
RUN python -m venv /venv && \
    /venv/bin/python -m pip install --upgrade pip setuptools wheel && \
    /venv/bin/python -m pip install -r requirements.txt

# Copy project files
COPY . .

# Set entrypoint to run tests by default
ENTRYPOINT ["/venv/bin/python", "auto_test.py"]
