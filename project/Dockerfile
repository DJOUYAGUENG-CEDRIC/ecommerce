# Dockerfile for FastAPI app
FROM python:3.11-slim

# set workdir
WORKDIR /usr/src/app

# install system deps for ffmpeg (hls) if needed (optional)
RUN apt-get update && apt-get install -y --no-install-recommends ffmpeg build-essential && rm -rf /var/lib/apt/lists/*

# copy requirements first for cached layers
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# copy app
COPY . .

# expose port
ENV PORT=8000
EXPOSE 8000

# run (use uvicorn_start.py or direct uvicorn)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
