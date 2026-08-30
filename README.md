# Puresoft Recommendation System

A recommendation engine for an e-commerce platform that combines user behavior analysis with semantic product search. The project uses FastAPI for the backend, MongoDB for storage, Qdrant for vector similarity search, and collaborative filtering models for personalized product suggestions.

## Overview

This system helps recommend products to users based on:

- User interaction history
- Product similarity and semantic matching
- Collaborative filtering using SVD/SVD++ models
- Search-based recommendations using embeddings

It is designed for product catalogs and online shopping experiences where recommendation quality matters.

## Features

- Personalized product recommendations for users
- Collaborative filtering with scikit-surprise
- Semantic product search using sentence embeddings
- Qdrant vector database for fast nearest-neighbor search
- MongoDB storage for product and interaction data
- REST API with FastAPI and Swagger documentation
- Support for supplier product data collection and embedding generation

## Tech Stack

- Python
- FastAPI
- Uvicorn
- MongoDB
- Qdrant
- scikit-surprise
- sentence-transformers
- Pandas, NumPy
- Docker and Docker Compose
- python-dotenv

## Project Structure

```text
puresoft_recommendation_system/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── embeddings.py
│   ├── qdrant.py
│   ├── recommendation.py
│   ├── database/
│   │   ├── __init__.py
│   │   └── database.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── models.py
│   │   └── train_collaborative.py
│   ├── routes/
│   │   └── __init__.py
│   ├── services/
│   │   └── __init__.py
│   └── utils/
│       └── __init__.py
├── scripts/
│   ├── api_client.py
│   ├── check_qdrant.py
│   ├── config.py
│   ├── create_embeddings.py
│   ├── create_qdrant_collection.py
│   ├── explore_data.py
│   ├── load_products.py
│   ├── search_product.py
│   ├── upload_to_qdrant.py
│   └── user_tracking.py
├── data/
├── suppliers/
├── .env
├── docker-compose.yml
├── requirements.txt
├── QUICK_START.md
├── PROJECT_DOCUMENTATION.md
├── SETUP.bat
├── run_server.bat
├── run_server.sh
├── setup.sh
├── README.md
├── *.ipynb
└── *.json
```

## Prerequisites

Before running the project, make sure you have:

- Python 3.10+ installed
- Docker Desktop (or Docker Engine) running
- Git installed
- Access to the project folder locally

## Environment Variables

Create a `.env` file in the project root with values similar to:

```env
WEBSITE_LINK=https://example.com
MONGO_URI=mongodb://admin:admin123@localhost:27117
DATABASE_NAME=recommendation_system
COLLECTION_NAME=user_interactions
collection_vector=products_vectors
embedding_model=all-MiniLM-L6-v2
```

Update these values based on your local or deployment environment.

## Quick Start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Start required services

```bash
docker-compose up -d
```

### 3. Run the API

Windows:

```bat
run_server.bat
```

Linux/macOS:

```bash
./run_server.sh
```

Or directly with Uvicorn:

```bash
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### 4. Open API documentation

Visit:

```text
http://localhost:8000/docs
```

## Main API Endpoints

The service exposes recommendation and search endpoints through FastAPI, including:

- Health check at `/`
- Product recommendations
- Product search by semantic similarity
- User interaction tracking

## Data Flow

1. Product data is loaded from suppliers or JSON files.
2. Product metadata is stored in MongoDB.
3. Embeddings are generated for product text.
4. Embeddings are uploaded to Qdrant.
5. User interactions are tracked and stored.
6. Recommendations are generated using collaborative filtering and vector search.

## Useful Scripts

- `scripts/load_products.py` — load products into storage
- `scripts/create_embeddings.py` — generate embeddings for products
- `scripts/upload_to_qdrant.py` — upload vectors to Qdrant
- `scripts/user_tracking.py` — track user actions
- `scripts/search_product.py` — test semantic product search
- `scripts/check_qdrant.py` — validate Qdrant connectivity

## Troubleshooting

### Docker not running
Start Docker Desktop and retry the Docker commands.

### Port already in use
Check which service is using port `8000` or `6333` and stop it before starting again.

### MongoDB connection issues
Verify the MongoDB container is running and confirm the connection string in `.env`.

### Dependency errors
Reinstall project dependencies:

```bash
pip install -r requirements.txt --force-reinstall
```

## Notes

This project includes several support documents:

- `QUICK_START.md` for quick setup steps
- `PROJECT_DOCUMENTATION.md` for technical documentation
- `docker-compose.yml` for service orchestration

## Next Step

If you want to publish this project on GitHub, you can initialize a Git repository and push it to your remote repository using:

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin <your-github-repo-url>
git push -u origin main
```
