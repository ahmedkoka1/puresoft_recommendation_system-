@echo off
REM Quick Start Script - Run FastAPI Server
REM This script starts the recommendation system API server

echo.
echo ========================================
echo  Puresoft Recommendation System
echo  FastAPI Server Launcher
echo ========================================
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.8+ from https://www.python.org/
    pause
    exit /b 1
)

REM Check if Docker containers are running
docker ps | findstr mongodb >nul
if errorlevel 1 (
    echo WARNING: MongoDB container is not running!
    echo Please start Docker containers first:
    echo   docker-compose up -d
    echo.
    pause
    exit /b 1
)

echo [✓] MongoDB is running
echo [✓] Python is installed
echo.

echo Starting FastAPI Server...
echo.
echo ========================================
echo  Server Information:
echo ========================================
echo   API URL:      http://localhost:8000
echo   Swagger UI:   http://localhost:8000/docs
echo   ReDoc:        http://localhost:8000/redoc
echo   MongoDB:      mongodb://admin:admin123@localhost:27117
echo   Qdrant:       http://localhost:6333/dashboard
echo ========================================
echo.
echo Press Ctrl+C to stop the server
echo.

python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

pause
