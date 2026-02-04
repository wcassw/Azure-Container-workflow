# Use slim Python base
FROM python:3.11-slim

# Set non-root user
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Create app user and directory
RUN groupadd -r app && useradd -r -g app app
WORKDIR /app

# Install system deps for uvicorn (minimal)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy and install dependencies
COPY app/requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy app code
COPY app/ ./app
COPY app/main.py ./main.py

# Change ownership and switch user
RUN chown -R app:app /app
USER app

# Expose port and start
EXPOSE 8000
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "1"]
