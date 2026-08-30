#!/bin/bash
# Puresoft Recommendation System - Linux/Mac Setup & Deployment Script

echo "========================================"
echo " Puresoft Recommendation System Setup"
echo "========================================"
echo ""

# Check Python
echo "[1/7] Checking Python installation..."
if ! command -v python &> /dev/null; then
    echo "ERROR: Python is not installed"
    exit 1
fi
python --version
echo "PASS: Python found"
echo ""

# Check Docker
echo "[2/7] Checking Docker installation..."
if ! command -v docker &> /dev/null; then
    echo "ERROR: Docker is not installed"
    echo "Please install Docker from https://docs.docker.com/get-docker/"
    exit 1
fi
docker --version
echo "PASS: Docker found"
echo ""

# Check Docker Daemon
echo "[3/7] Checking Docker daemon..."
if ! docker ps &> /dev/null; then
    echo "ERROR: Docker daemon is not running"
    echo "Please start Docker and run this script again"
    exit 1
fi
echo "PASS: Docker daemon is running"
echo ""

# Install Python dependencies
echo "[4/7] Installing Python dependencies..."
pip install -r requirements.txt -q
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to install dependencies"
    exit 1
fi
echo "PASS: Dependencies installed"
echo ""

# Start Docker containers
echo "[5/7] Starting Docker containers..."
docker-compose down -v 2>/dev/null
docker-compose up -d
if [ $? -ne 0 ]; then
    echo "ERROR: Failed to start containers"
    exit 1
fi
echo "PASS: Containers started"
echo ""

# Wait for services
echo "[6/7] Waiting for services to be ready..."
sleep 10
echo ""

# Display next steps
echo "[7/7] Database initialization (manual)"
echo ""

echo "========================================"
echo " Setup Complete!"
echo "========================================"
echo ""
echo "Next steps:"
echo "1. Verify services:"
echo "   docker ps"
echo ""
echo "2. Check MongoDB:"
echo "   docker exec mongodb mongosh -u admin -p password"
echo ""
echo "3. Check Qdrant:"
echo "   Open http://localhost:6333/dashboard"
echo ""
echo "4. Initialize data (if needed):"
echo "   python scripts/load_products.py"
echo "   python scripts/create_embeddings.py"
echo "   python scripts/create_qdrant_collection.py"
echo "   python scripts/upload_to_qdrant.py"
echo ""
echo "5. Train model (if needed):"
echo "   python app/models/train_collaborative.py"
echo ""
echo "6. Start FastAPI server:"
echo "   python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000"
echo ""
echo "7. Access API:"
echo "   http://localhost:8000/docs"
echo ""
