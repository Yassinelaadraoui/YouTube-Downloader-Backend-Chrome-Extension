# Use slim Python image
FROM python:3.11-slim

# Install system dependencies including git
RUN apt-get update && \
    apt-get install -y ffmpeg curl git && \
    rm -rf /var/lib/apt/lists/*


# Set working directory
WORKDIR /app

# Copy dependencies and install
COPY requirements.txt .
RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r requirements.txt

# Copy app code
COPY server.py .

# Expose port for Cloud Run
EXPOSE 8080

# Run Flask
CMD ["python", "server.py"]
