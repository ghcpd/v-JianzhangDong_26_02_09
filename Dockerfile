# Use the official Python image from the Docker Hub
FROM python:3.14-slim

# Set the working directory in the container
WORKDIR /app

# Copy the requirements file into the container
COPY requirements.txt .

# Install the dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application code
COPY . .

# Expose any ports if needed (assuming none for now)
# EXPOSE 8000

# Command to run the application (adjust as needed)
# CMD ["python", "app/main.py"]