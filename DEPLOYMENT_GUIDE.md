# Puresoft Recommendation System - Deployment Guide

## 🚀 Quick Start (Windows)

### Prerequisites
- **Docker Desktop** installed and running
- **Python 3.8+** installed
- **Git** (optional, for version control)

### Step-by-Step Setup

#### 1. Start Docker Desktop
```
Click on Docker Desktop icon in Windows Start Menu
Wait for Docker Desktop to fully load (check system tray)
```

#### 2. Run Setup Script
```bash
# Run the automated setup script
.\SETUP.bat
```

#### 3. Verify Services
```bash
# Check if containers are running
docker ps

# Expected output:
# - mongodb container running on port 27117
# - qdrant container running on port 6333
```

---

## 🚀 Manual Setup (Step-by-Step)

### Step 1: Install Dependencies
```bash
cd d:\puresoft_train\puresoft_recommendation_system
pip install -r requirements.txt
```

### Step 2: Start Docker Containers
```bash
docker-compose up -d
```

### Step 3: Wait for Services to Initialize
```bash
# Wait 10-15 seconds for MongoDB and Qdrant to start
ping localhost -n 10
```

### Step 4: Initialize Data (Optional - if you have data files)
```bash
# Load products into MongoDB
python scripts/load_products.py

# Create embeddings for products
python scripts/create_embeddings.py

# Create Qdrant collection
python scripts/create_qdrant_collection.py

# Upload embeddings to Qdrant
python scripts/upload_to_qdrant.py
```

### Step 5: Train ML Model (Optional - if you have interaction data)
```bash
python app/models/train_collaborative.py
```

### Step 6: Start FastAPI Server
```bash
# Development mode (with auto-reload)
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Or production mode
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Step 7: Access the API
```
Swagger UI: http://localhost:8000/docs
ReDoc: http://localhost:8000/redoc
API Health: http://localhost:8000/
```

---

## 🐳 Docker Container Management

### View Running Containers
```bash
docker ps
```

### View Container Logs
```bash
# MongoDB logs
docker logs mongodb

# Qdrant logs
docker logs qdrant
```

### Stop Containers
```bash
docker-compose down
```

### Stop Containers and Remove Volumes
```bash
docker-compose down -v
```

### Restart Containers
```bash
docker-compose restart
```

---

## 📊 Service URLs

| Service | URL | Purpose |
|---------|-----|---------|
| FastAPI API | http://localhost:8000 | REST API endpoints |
| Swagger UI | http://localhost:8000/docs | Interactive API documentation |
| ReDoc | http://localhost:8000/redoc | Alternative API documentation |
| MongoDB | localhost:27117 | Database (local access only) |
| Qdrant REST | http://localhost:6333 | Vector database REST API |
| Qdrant Web UI | http://localhost:6333/dashboard | Qdrant dashboard |

---

## 🧪 Testing the API

### Health Check
```bash
curl http://localhost:8000/
```

### Get Recommendations (requires trained model)
```bash
curl http://localhost:8000/recommend/user_123
```

### Search Products by Text
```bash
curl "http://localhost:8000/search-recommend?query=قلم%20روج&limit=5"
```

### Track User Interaction
```bash
curl -X POST http://localhost:8000/track \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "user_123",
    "product_id": "prod_456",
    "event": "click",
    "score": 3.5
  }'
```

---

## 🔍 Verification Checklist

### MongoDB Check
```bash
docker exec mongodb mongosh --eval "db.adminCommand('ping')"
# Should return: { ok: 1 }
```

### Qdrant Check
```bash
curl http://localhost:6333/health
# Should return: { "status": "ok" }
```

### FastAPI Check
```bash
curl http://localhost:8000/
# Should return: { "message": "Recommendation System API Running" }
```

---

## 🆘 Troubleshooting

### Docker Daemon Not Running
**Problem**: "failed to connect to the docker API"
**Solution**:
1. Open Docker Desktop application
2. Wait 2-3 minutes for Docker to start
3. Retry the docker command

### Port Already in Use
**Problem**: "Address already in use"
**Solution**:
```bash
# Find process using port
netstat -ano | findstr :8000

# Kill the process
taskkill /PID <PID> /F

# Or change FastAPI port
python -m uvicorn app.main:app --port 8001
```

### MongoDB Connection Failed
**Problem**: "Connection refused" on port 27117
**Solution**:
```bash
# Check if container is running
docker ps | findstr mongodb

# If not running, restart containers
docker-compose restart mongodb

# Wait 5 seconds and try again
```

### Qdrant Connection Failed
**Problem**: "Connection refused" on port 6333
**Solution**:
```bash
# Check Qdrant logs
docker logs qdrant

# Restart Qdrant
docker-compose restart qdrant
```

### Module Import Errors
**Problem**: "ModuleNotFoundError"
**Solution**:
```bash
# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Or create fresh virtual environment
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

---

## 📦 Production Deployment

### Environment Variables (.env)
Create or update your `.env` file with production values:

```
# MongoDB
MONGO_URI=mongodb+srv://user:password@cluster.mongodb.net
DATABASE_NAME=recommendation_system
COLLECTION_NAME=user_interactions
MONGO_INITDB_ROOT_USERNAME=admin
MONGO_INITDB_ROOT_PASSWORD=secure_password

# Qdrant
collection_vector=products_vectors
embedding_model=all-MiniLM-L6-v2

# API
WEBSITE_LINK=https://yourdomain.com
```

### Docker Compose Production
```bash
# Use production compose file
docker-compose -f docker-compose.yml -f docker-compose.prod.yml up -d
```

### API Server (Production)
```bash
# Using gunicorn for production
pip install gunicorn

gunicorn -w 4 -k uvicorn.workers.UvicornWorker app.main:app \
  --bind 0.0.0.0:8000 \
  --access-logfile - \
  --error-logfile -
```

### Performance Optimization
```
1. Enable MongoDB indexing
2. Configure Qdrant cache settings
3. Use CDN for static content
4. Implement API rate limiting
5. Add monitoring and logging
6. Use Redis for caching
```

---

## 📝 Logs & Monitoring

### FastAPI Logs
```bash
# View logs in terminal (where server is running)
```

### Docker Container Logs
```bash
# All services
docker-compose logs -f

# Specific service
docker-compose logs -f mongodb
docker-compose logs -f qdrant
```

### Database Queries
```bash
# Check MongoDB collections
docker exec mongodb mongosh \
  --eval "db.getSiblingDB('recommendation_system').getCollectionNames()"

# Check user interactions
docker exec mongodb mongosh \
  --eval "db.getSiblingDB('recommendation_system').user_interactions.find().limit(5)"
```

---

## 🎯 Next Steps After Deployment

1. **Load Sample Data**: Use provided JSON files in `/suppliers/` folder
2. **Train Models**: Run collaborative filtering training
3. **Verify API**: Test endpoints using Swagger UI
4. **Monitor Performance**: Check server logs and database metrics
5. **Scale**: Deploy with load balancer for production
6. **Backup**: Set up MongoDB and Qdrant backups

---

## 📚 Additional Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [MongoDB Documentation](https://docs.mongodb.com/)
- [Qdrant Documentation](https://qdrant.tech/documentation/)
- [Docker Documentation](https://docs.docker.com/)
- [scikit-surprise Documentation](https://surprise.readthedocs.io/)

---

**Last Updated**: 2026-08-31  
**Version**: 1.0.0
