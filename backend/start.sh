#!/bin/bash
set -e

echo "=== Ensuring data directories ==="
mkdir -p /data/uploads /data/outputs /data/weights

echo "=== Starting Redis ==="
redis-server --daemonize yes --port 6379
sleep 1

echo "=== Checking Redis ==="
redis-cli ping || (echo "Redis failed to start" && exit 1)

echo "=== Starting Celery Worker ==="
export C_FORCE_ROOT=1
celery -A app.worker.celery_app.celery_app worker --loglevel=info --concurrency=2 &

echo "=== Starting FastAPI on port 7860 ==="
uvicorn app.main:app --host 0.0.0.0 --port 7860