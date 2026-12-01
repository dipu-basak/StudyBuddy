#!/usr/bin/env bash
set -e

echo "Starting FastAPI backend..."
cd backend
uvicorn app.main:app --host 0.0.0.0 --port 8000 &

echo "Starting Flet frontend in web server mode..."
cd ../frontend
# Hugging Face Spaces exposes port 7860
export FLET_SERVER_PORT=7860
flet run main.py --web --port 7860 --host 0.0.0.0
