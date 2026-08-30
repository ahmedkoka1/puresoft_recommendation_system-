# Puresoft Recommendation System - Quick Reference Guide

## 🚀 Quick Start (< 5 minutes)

### For Windows Users:

```batch
# 1. Start Docker Desktop (if not already running)
# 2. Open Command Prompt in project folder
# 3. Start containers
docker-compose up -d

# 4. Verify services are running
verify_services.bat

# 5. Start the API server
run_server.bat

# 6. Open API documentation
# Browser: http://localhost:8000/docs
```

### For Mac/Linux Users:

```bash
# 1. Open Terminal in project folder
# 2. Start containers
docker-compose up -d

# 3. Make scripts executable
chmod +x setup.sh run_server.sh

# 4. Verify services
./setup.sh

# 5. Start the API server
./run_server.sh

# 6. Open API documentation
# Browser: http://localhost:8000/docs
```

---

## 📁 Project Structure - Quick Reference

```
puresoft_recommendation_system/
├── app/                    # Main application
│   ├── main.py            # FastAPI app
│   ├── recommendation.py  # Recommendation logic
│   ├── embeddings.py      # Text embeddings
│   └── qdrant.py          # Vector DB client
├── scripts/               # Utility scripts
│   ├── load_products.py
│   ├── create_embeddings.py
│   └── user_tracking.py
├── docker-compose.yml     # Container config
├── requirements.txt       # Python dependencies
├── .env                   # Environment variables
├── SETUP.bat / setup.sh   # Auto-setup scripts
├── run_server.bat / run_server.sh  # Start server
└── verify_services.bat    # Check services
```

---

## 🎯 Main Commands

### Setup & Installation
```bash
# Install dependencies
pip install -r requirements.txt

# Start Docker containers
docker-compose up -d

# Stop containers
docker-compose down

# Restart containers
docker-compose restart
```

### Running the Server
```bash
# Development (with auto-reload)
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Production
python -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### Database Management
```bash
# MongoDB shell
docker exec -it mongodb mongosh -u admin -p admin123

# Check databases
show dbs

# Use recommendation_system database
use recommendation_system

# View collections
show collections

# Query interactions
db.user_interactions.find().limit(5)
```

### Vector Database (Qdrant)
```bash
# Open Qdrant UI
# Browser: http://localhost:6333/dashboard

# Health check
curl http://localhost:6333/health

# List collections
curl http://localhost:6333/collections
```

---

## 🧪 API Testing

### Using cURL

```bash
# Health check
curl http://localhost:8000/

# Get recommendations
curl http://localhost:8000/recommend/user_123

# Search products
curl "http://localhost:8000/search-recommend?query=قلم%20روج&limit=5"

# Track interaction
curl -X POST http://localhost:8000/track \
  -H "Content-Type: application/json" \
  -d '{"user_id": "user_123", "product_id": "prod_456", "event": "click", "score": 3}'
```

### Using Swagger UI
```
Open: http://localhost:8000/docs
Interactive API testing interface with all endpoints
```

---

## 🔧 Configuration

### Environment Variables (.env)

```
WEBSITE_LINK=https://afaq-stores.com
MONGO_URI=mongodb://admin:admin123@localhost:27117
DATABASE_NAME=recommendation_system
COLLECTION_NAME=user_interactions
collection_vector=products_vectors
embedding_model=all-MiniLM-L6-v2
```

Edit `.env` file to change configuration:
- Database credentials
- API URL
- Model settings

---

## 🚨 Common Issues & Fixes

### Issue: Docker not running
```
Solution: Start Docker Desktop application
Wait 2-3 minutes, then retry
```

### Issue: Port 8000 already in use
```
Solution: Kill process using port
Windows: netstat -ano | findstr :8000
        taskkill /PID <PID> /F
```

### Issue: MongoDB connection refused
```
Solution: Check container status
docker ps | grep mongodb
docker logs mongodb
docker-compose restart mongodb
```

### Issue: Module not found error
```
Solution: Reinstall dependencies
pip install -r requirements.txt --force-reinstall
```

---

## 📊 Service URLs Reference

| Service | URL |
|---------|-----|
| **API** | http://localhost:8000 |
| **Swagger Docs** | http://localhost:8000/docs |
| **ReDoc** | http://localhost:8000/redoc |
| **Qdrant Dashboard** | http://localhost:6333/dashboard |
| **MongoDB** | mongodb://admin:admin123@localhost:27117 |

---

## 📈 Data Initialization (Optional)

If you have product/user data:

```bash
# 1. Load products into MongoDB
python scripts/load_products.py

# 2. Create embeddings
python scripts/create_embeddings.py

# 3. Setup Qdrant collection
python scripts/create_qdrant_collection.py

# 4. Upload embeddings
python scripts/upload_to_qdrant.py

# 5. Train ML model
python app/models/train_collaborative.py
```

---

## 📚 Important Files

| File | Purpose |
|------|---------|
| `app/main.py` | FastAPI entry point |
| `docker-compose.yml` | Container setup |
| `.env` | Configuration |
| `requirements.txt` | Python dependencies |
| `DEPLOYMENT_GUIDE.md` | Full deployment docs |
| `PROJECT_DOCUMENTATION.md` | Technical details |

---

## ✅ Deployment Checklist

- [ ] Python 3.8+ installed
- [ ] Docker Desktop installed and running
- [ ] Clone/extract project
- [ ] Install dependencies: `pip install -r requirements.txt`
- [ ] Start containers: `docker-compose up -d`
- [ ] Verify services: `verify_services.bat`
- [ ] Start server: `run_server.bat`
- [ ] Test API: Open http://localhost:8000/docs
- [ ] Load data (if applicable)
- [ ] Train model (if applicable)

---

## 🎓 Learning Resources

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [MongoDB Guide](https://docs.mongodb.com/)
- [Qdrant Vector DB](https://qdrant.tech/)
- [Docker Tutorial](https://docs.docker.com/get-started/)

---

## 📞 Support

For issues, check:
1. DEPLOYMENT_GUIDE.md - Detailed troubleshooting
2. Docker logs: `docker-compose logs -f`
3. API docs: http://localhost:8000/docs

---

**Version**: 1.0.0  
**Last Updated**: 2026-08-31
