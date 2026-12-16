
# 1. Use an official Python image
FROM python:3.12-slim

# 2. Set the working directory
WORKDIR /app

# 3. Configure Python
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV DB_PATH=/data/houserent.db

# 4. Install Python dependencies
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy application source code
COPY . .

# 6. Create persistent data directory
RUN mkdir -p /data

# 7. Expose application port
EXPOSE 5000

# 8. Start Flask through Gunicorn
CMD ["gunicorn", "--workers", "2", "--bind", "0.0.0.0:5000", "app:app"]
