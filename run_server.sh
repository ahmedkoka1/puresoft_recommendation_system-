#!/bin/bash
# Quick Start Script - Run FastAPI Server (Linux/Mac)

echo ""
echo "========================================"
echo " Puresoft Recommendation System"
echo " FastAPI Server Launcher"
echo "========================================"
echo ""

# Check if Python is available
if ! command -v python &> /dev/null; then
    echo "ERROR: Python is not installed"
    exit 1
fi

# Check if Docker containers are running
if ! docker ps | grep -q mongodb; then
    echo "WARNING: MongoDB container is not running!"
    echo "Please start Docker containers first:"
    echo "  docker-compose up -d"
    exit 1
fi

echo "[✓] MongoDB is running"
echo "[✓] Python is installed"
echo ""

echo "Starting FastAPI Server..."
echo ""
echo "========================================"
echo " Server Information:"
echo "========================================"
echo "  API URL:      http://localhost:8000"
echo "  Swagger UI:   http://localhost:8000/docs"
echo "  ReDoc:        http://localhost:8000/redoc"
echo "  MongoDB:      mongodb://admin:admin123@localhost:27117"
echo "  Qdrant:       http://localhost:6333/dashboard"
echo "========================================"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
