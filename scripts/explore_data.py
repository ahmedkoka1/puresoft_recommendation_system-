from pymongo import MongoClient
from dotenv import load_dotenv
import os
import json
from datetime import datetime
load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))

db = client[os.getenv("DATABASE_NAME")]
collection = db[os.getenv("COLLECTION_NAME")]

print("Number of products:", collection.count_documents({}))

products_collection = db["products"]

interaction_collection = db["user_interactions"]
print (f"this is  {interaction_collection}")
product = collection.find_one()

print(json.dumps(product, indent=4, ensure_ascii=False, default=str))
def create_text(product):
    return " ".join([
        str(product.get("content", "")),
        str(product.get("metadata", {}).get("category", ""))
    ])


def data_text():
    text = create_text(product)
    return text
interaction_collection.insert_one({
    "user_id": "user_001",
    "product_id": "9580",
    "event": "view",
    "timestamp": datetime.utcnow()
})