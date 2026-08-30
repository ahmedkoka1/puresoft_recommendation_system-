from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

client = MongoClient(os.getenv("MONGO_URI"))

db = client[os.getenv("DATABASE_NAME")]

collection = db[os.getenv("COLLECTION_NAME")]

print("Connected Successfully")

print("Number of Products:", collection.count_documents({}))

product = collection.find_one()

print(product)

