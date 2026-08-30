from fastapi import FastAPI, BackgroundTasks
from datetime import datetime, timezone

from pymongo import MongoClient
import joblib

from app.recommendation import recommend_products
from app.database.database import interaction_collection
from app.models.models import Interaction
from scripts.user_tracking import user_tracking, get_next_user_id
# -----------------------------
# MongoDB Connection
# -----------------------------

client = MongoClient(
    "mongodb://localhost:27117"
)

db = client["recommendation_system"]

collection = db["user_interactions"]

# -----------------------------
# Load Collaborative Model
# -----------------------------

model = joblib.load(
    "app/models/svd_model.pkl"
)


# Get all products
all_products = collection.distinct(
    "product_id"
)


# -----------------------------
# FastAPI
# -----------------------------

app = FastAPI(
    title="Afaq Recommendation System"
)



# -----------------------------
# Home
# -----------------------------

@app.get("/")
def home():

    return {
        "message": "Recommendation System API Running"
    }




# -----------------------------
# Get User History
# -----------------------------

def get_user_products(user_id: str):

    interactions = collection.find(
        {
            "user_id": user_id
        },
        {
            "_id": 0,
            "product_id": 1,
            "event": 1,
            "score": 1,
            "timestamp": 1
        }
    )

    return list(interactions)



# -----------------------------
# Collaborative Recommendation
# -----------------------------

@app.get("/recommend/{user_id}")
def recommend(user_id: str):


    recommendations = recommend_products(
        user_id,
        all_products,
        model
    )


    return {
        "user_id": user_id,
        "recommendations": [
            {
                "product_id": product,
                "score": float(score)
            }
            for product, score in recommendations
        ]
    }



# -----------------------------
# Search Recommendation
# (your old endpoint)
# -----------------------------

@app.get("/search-recommend")
def search_recommend(
    query: str,
    limit: int = 5
):

    return recommend_products(
        query,
        limit
    )



# -----------------------------
# Tracking User Interaction
# -----------------------------

@app.post("/track")
def track(
    interaction: Interaction , 
):
    
    interaction_data = interaction.model_dump()


    interaction_data["timestamp"] = datetime.now(
        timezone.utc
    )


    result = interaction_collection.insert_one(
        interaction_data
    )


    return {
        "message": "Interaction saved successfully",
        "interaction_id": str(result.inserted_id)
    }
@app.post("/start-tracking")
def start_tracking(
    background_tasks: BackgroundTasks
):

    user_id = get_next_user_id()


    background_tasks.add_task(
        user_tracking,
        user_id=user_id,
        duration_sec=300
    )


    return {
        "message": "User tracking started",
        "user_id": user_id
    }