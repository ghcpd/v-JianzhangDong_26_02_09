# Use official Python runtime as base image
FROM python:3.14-slim

# Set environment variables
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1

# Set working directory
WORKDIR /app

# Copy requirements file
COPY requirements.txt .

# Install dependencies
RUN pip install --upgrade pip && \
    pip install -r requirements.txt

# Copy application files
COPY app/ ./app/
COPY tests/ ./tests/

# Create logs directory
RUN mkdir -p logs

# Set default command
CMD ["python", "-m", "pytest", "tests/"]
