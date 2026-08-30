from pymongo import MongoClient
from dotenv import load_dotenv
import os
#connection between the mongodb , fastapi 
load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))

db = client[os.getenv("DATABASE_NAME")]

products_collection = db["products"]

interaction_collection = db["user_interactions"]