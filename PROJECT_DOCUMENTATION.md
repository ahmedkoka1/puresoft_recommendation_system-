# Puresoft Recommendation System - Project Documentation

## 📋 Project Overview

**Project Name:** Puresoft Recommendation System  
**Purpose:** A hybrid recommendation engine designed to suggest products to users based on their interaction history and product similarity. The system combines collaborative filtering with content-based filtering using vector embeddings.

**Target Domain:** E-commerce platform specializing in products (particularly from Afaq suppliers)

**Core Functionality:**
- Track user interactions (clicks, purchases, ratings)
- Recommend products based on collaborative filtering (SVD/SVDpp)
- Search and rank products using semantic similarity (vector embeddings)
- Store user behavior and product data in MongoDB
- Utilize vector database for fast similarity search

---

## 🛠️ Technologies Used

### Backend Framework & API
| Technology | Version | Purpose |
|---|---|---|
| **FastAPI** | Latest | Modern, high-performance Python web framework for building REST APIs |
| **Uvicorn** | Latest | ASGI server to run FastAPI applications |

### Databases
| Technology | Purpose |
|---|---|
| **MongoDB** | NoSQL database for storing user interactions and product details |
| **Qdrant** | Vector database for semantic search using embeddings |

### Machine Learning & Data Processing
| Technology | Purpose |
|---|---|
| **scikit-surprise** | Collaborative filtering algorithms (SVD, SVDpp) |
| **sentence-transformers** | Generate semantic embeddings for products using pre-trained models |
| **torch** | Deep learning framework (dependency for sentence-transformers) |
| **pandas** | Data manipulation and analysis |
| **numpy** | Numerical computations |
| **joblib** | Model serialization (save/load trained models) |

### Configuration & Environment
| Technology | Purpose |
|---|---|
| **python-dotenv** | Load environment variables from .env file |
| **pydantic-settings** | Settings management and validation |

### DevOps & Containerization
| Technology | Purpose |
|---|---|
| **Docker** | Container orchestration |
| **Docker Compose** | Multi-container application setup |

### Data Collection
| Technology | Purpose |
|---|---|
| **Web Scraping Scripts** | Collect product data from Afaq suppliers |

---

## 📁 Project Architecture

### Directory Structure

```
puresoft_recommendation_system/
├── app/                          # Main application package
│   ├── __init__.py
│   ├── main.py                   # FastAPI entry point
│   ├── embeddings.py             # Embedding generation utility
│   ├── qdrant.py                 # Qdrant vector DB client setup
│   ├── recommendation.py         # Core recommendation logic
│   ├── database/
│   │   ├── __init__.py
│   │   └── database.py           # MongoDB connection and collections
│   ├── models/
│   │   ├── __init__.py
│   │   ├── models.py             # Pydantic data models
│   │   └── train_collaborative.py # Model training script (SVD/SVDpp)
│   ├── routes/
│   │   └── __init__.py           # API endpoint routes (extendable)
│   ├── services/
│   │   └── __init__.py           # Business logic services
│   └── utils/
│       └── __init__.py           # Utility functions
│
├── scripts/                      # Utility scripts for setup & operations
│   ├── config.py                 # Configuration settings class
│   ├── api_client.py             # API testing/client utilities
│   ├── check_qdrant.py           # Verify Qdrant connection
│   ├── create_embeddings.py      # Generate embeddings for products
│   ├── create_qdrant_collection.py # Initialize Qdrant collection
│   ├── explore_data.py           # Data exploration utilities
│   ├── load_products.py          # Load products into MongoDB
│   ├── search_product.py         # Semantic product search
│   ├── upload_to_qdrant.py       # Upload embeddings to Qdrant
│   └── user_tracking.py          # User interaction tracking
│
├── suppliers/                    # Product data from suppliers
│   ├── user_events.json
│   ├── product_details*.json
│   ├── products_links*.json
│   ├── unique_products*.json
│   └── UserInteractions_windows.py
│
├── data/                         # Processed data directory
│
├── docker-compose.yml            # Docker containers configuration
├── requirements.txt              # Python dependencies
├── *.ipynb                       # Jupyter notebooks for exploration
└── *.json                        # Data files (products, events, etc.)
```

---

## 🏗️ System Architecture

### Architecture Diagram Flow

```
┌─────────────────────────────────────────────────────────────┐
│                   USER APPLICATION                          │
└────────────────────┬────────────────────────────────────────┘
                     │
        ┌────────────┴────────────┐
        │                         │
        ▼                         ▼
┌──────────────────┐    ┌──────────────────┐
│   FastAPI        │    │  User Tracking   │
│   REST API       │    │  System          │
└──────┬───────────┘    └────────┬─────────┘
       │                         │
       └────────────┬────────────┘
                    │
        ┌───────────┴───────────┐
        │                       │
        ▼                       ▼
┌──────────────────┐    ┌──────────────────┐
│   MongoDB        │    │  Qdrant          │
│  - Products      │    │  Vector DB       │
│  - Interactions  │    │  - Embeddings    │
│  - User History  │    │  - Similarity    │
└────────┬─────────┘    └────────┬─────────┘
         │                       │
    ┌────┴───────────────────────┘
    │
    ▼
┌──────────────────────────────┐
│ Recommendation Engine        │
│ - Collaborative Filtering    │
│ - SVD/SVDpp Models           │
│ - Content-Based Filtering    │
│ - Hybrid Recommendations     │
└──────────────────────────────┘
```

### Data Flow

1. **Data Ingestion**: Product data scraped from Afaq suppliers → Stored in MongoDB
2. **Embedding Generation**: Products → SentenceTransformer → Vector embeddings
3. **Vector Storage**: Embeddings → Qdrant for fast similarity search
4. **Model Training**: User interactions → Collaborative filtering model (SVD/SVDpp)
5. **Recommendation Generation**: User ID + Model → Ranked product recommendations
6. **Search**: Query text → Embedded → Qdrant search → Similar products

---

## 🎯 Key Features

### 1. Collaborative Filtering Recommendations
- **Algorithm**: SVD (Singular Value Decomposition) / SVDpp
- **Data Source**: User interaction scores (1-5 rating scale)
- **Functionality**: Predicts user preferences based on similar users' behaviors
- **API Endpoint**: `GET /recommend/{user_id}`

### 2. Semantic Product Search
- **Embedding Model**: `all-MiniLM-L6-v2` (384-dimensional)
- **Query Process**: Convert text query → embedding → Qdrant similarity search
- **Language Support**: Arabic & English
- **Use Case**: Find products similar to a search term or product

### 3. User Interaction Tracking
- **Tracked Events**: Page views, clicks, purchases, ratings
- **Storage**: MongoDB `user_interactions` collection
- **Fields**: user_id, product_id, event_type, score, timestamp

### 4. Product Management
- **Storage**: MongoDB `products` collection
- **Data**: Product details (name, description, price, images, etc.)
- **Vectors**: 384-dimensional embeddings stored in Qdrant

### 5. Rest API Endpoints
- `GET /` - Health check
- `GET /recommend/{user_id}` - Get product recommendations
- Additional routes can be extended in `app/routes/`

---

## 📊 Data Models

### User Interaction Model
```python
{
    "user_id": "string",
    "product_id": "string",
    "event": "click|view|purchase|rating",
    "score": 1-5,  # Rating or importance weight
    "timestamp": "ISO 8601 datetime"
}
```

### Product Model
```python
{
    "product_id": "string",
    "name": "string",
    "description": "string",
    "category": "string",
    "price": "float",
    "image_url": "string",
    "supplier": "string",
    "embedding": [384-dimensional vector]
}
```

### Recommendation Response
```python
{
    "user_id": "string",
    "recommendations": [
        {
            "product_id": "string",
            "score": "float",
            "rank": 1-5
        }
    ]
}
```

---

## 🚀 Setup & Deployment

### Prerequisites
- Python 3.8+
- Docker & Docker Compose
- MongoDB
- Qdrant

### Installation Steps

1. **Clone and enter project directory**
   ```bash
   cd puresoft_recommendation_system
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup environment variables (.env file)**
   ```
   MONGO_URI=mongodb://localhost:27117
   DATABASE_NAME=recommendation_system
   COLLECTION_NAME=user_interactions
   collection_vector=products_vectors
   embedding_model=all-MiniLM-L6-v2
   WEBSITE_LINK=https://afaq.com
   MONGO_INITDB_ROOT_USERNAME=admin
   MONGO_INITDB_ROOT_PASSWORD=password
   ```

5. **Start Docker containers**
   ```bash
   docker-compose up -d
   ```

6. **Initialize databases**
   ```bash
   python scripts/load_products.py           # Load products
   python scripts/create_embeddings.py       # Generate embeddings
   python scripts/create_qdrant_collection.py # Setup Qdrant
   python scripts/upload_to_qdrant.py        # Upload embeddings
   ```

7. **Train recommendation model**
   ```bash
   python app/models/train_collaborative.py
   ```

8. **Run FastAPI server**
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

### API Access
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

---

## 💡 Key Skills Required

### 1. **Machine Learning & Data Science**
- Collaborative filtering algorithms (SVD, matrix factorization)
- Recommendation systems design
- Model training and evaluation
- Hyperparameter tuning

### 2. **Natural Language Processing (NLP)**
- Text embeddings and vector representations
- Semantic similarity computation
- Multi-language text processing (Arabic/English)
- Pre-trained transformer models

### 3. **Backend Development**
- FastAPI framework and async programming
- REST API design principles
- Request/response handling
- Error handling and validation

### 4. **Database Technologies**
- MongoDB (document-oriented database)
- Vector databases (Qdrant)
- Database indexing and optimization
- NoSQL data modeling

### 5. **Web Scraping & Data Collection**
- Web scraping with Python
- Data parsing and cleaning
- JSON data handling
- ETL (Extract, Transform, Load) processes

### 6. **DevOps & Containerization**
- Docker and Docker Compose
- Container orchestration
- Environment management
- Production deployment

### 7. **Data Processing**
- Pandas for data manipulation
- NumPy for numerical operations
- Data validation with Pydantic
- Batch processing

### 8. **Software Engineering Practices**
- Project structure and organization
- Configuration management
- Version control (Git)
- Logging and monitoring

---

## 🔄 Workflow & Process

### Data Pipeline
1. **Web Scraping** → Collect product data from Afaq suppliers
2. **Data Cleaning** → Standardize and validate product information
3. **Embedding Generation** → Create vector representations
4. **Storage** → Save to MongoDB and Qdrant
5. **Model Training** → Train collaborative filtering model
6. **Serving** → FastAPI endpoints for recommendations

### User Interaction Flow
1. User interacts with products (view, click, purchase, rate)
2. Events tracked and stored in MongoDB
3. Model periodically retrained with new data
4. Recommendations generated based on user history and similar users

### Recommendation Generation
1. Receive user ID from API request
2. Load pre-trained SVDpp model
3. Predict scores for all products
4. Sort by score and return top N recommendations
5. Optionally enhance with content-based filtering

---

## 📈 Performance Considerations

### Optimization Areas
1. **Embedding Caching**: Pre-computed embeddings reduce computation time
2. **Vector Indexing**: Qdrant's HNSW indexing for fast similarity search
3. **Model Caching**: Joblib serialization for quick model loading
4. **MongoDB Indexing**: Indexes on user_id and product_id for query speed
5. **Async Processing**: FastAPI async endpoints for concurrent requests
6. **Batch Operations**: Process data in batches for memory efficiency

### Scalability
- Horizontal scaling: Multiple FastAPI instances behind load balancer
- Database scaling: MongoDB replication and sharding
- Cache layer: Redis for caching popular recommendations
- Async workers: Celery for background tasks

---

## 🔐 Security Considerations

- Environment variables for sensitive data (MongoDB credentials)
- Input validation using Pydantic models
- Rate limiting on API endpoints
- CORS configuration for cross-origin requests
- Authentication/Authorization (can be added to routes)
- API key management for external access

---

## 🧪 Testing & Validation

### Scripts Provided
- `check_qdrant.py`: Verify Qdrant connectivity
- `search_product.py`: Test semantic search functionality
- `api_client.py`: API endpoint testing
- `explore_data.py`: Data exploration and validation

### Jupyter Notebooks
- `afak_scrap.ipynb`: Web scraping and data collection
- `afaq_scraping.ipynb`: Enhanced scraping workflows
- Data exploration and analysis notebooks

---

## 📝 Configuration Files

### docker-compose.yml
Defines services:
- **MongoDB**: Database (port 27117)
- **Qdrant**: Vector DB (port 6333)
- Custom networks and volumes for data persistence

### requirements.txt
All Python dependencies pinned for reproducibility

### .env (Example)
Configuration for databases, models, and external services

---

## 🎓 Learning Path

To understand this project:
1. **Start**: Review `app/main.py` for API structure
2. **Data**: Explore `app/database/database.py` for data models
3. **ML**: Study `app/models/train_collaborative.py` for recommendation logic
4. **Search**: Examine `app/recommendation.py` and `scripts/search_product.py`
5. **Integration**: Check `docker-compose.yml` for system setup
6. **Deployment**: Follow setup steps in documentation

---

## 🚧 Future Enhancements

- [ ] Hybrid recommendation combining collaborative + content-based
- [ ] A/B testing framework for recommendation quality
- [ ] Real-time model updates with streaming data
- [ ] Advanced NLP features (aspect-based recommendations)
- [ ] Explainable AI for recommendation reasoning
- [ ] GraphQL API alongside REST
- [ ] Mobile app integration
- [ ] Recommendation explanation API
- [ ] Cold-start problem handling
- [ ] Diversity metrics in recommendations

---

## 📞 Support & Maintenance

### Common Issues
- MongoDB connection refused: Check docker-compose services
- Qdrant connection issues: Verify port 6333 accessibility
- Memory issues: Reduce batch sizes in processing scripts
- Slow recommendations: Check model training completeness

### Monitoring
- API health: FastAPI `/docs` endpoint
- Database status: MongoDB shell and Qdrant Web UI
- Model performance: Validation metrics on test sets
- User tracking: Query interaction collection

---

**Last Updated**: 2026-08-31  
**Project Status**: Active Development  
**Version**: 1.0.0
