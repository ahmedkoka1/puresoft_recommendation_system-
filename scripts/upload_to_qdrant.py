# Script to upload embeddings to Qdrant
# To be implemented

from pymongo import MongoClient
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct
from dotenv import load_dotenv
import os


load_dotenv()


# MongoDB
mongo_client = MongoClient(
    os.getenv("MONGO_URI")
)

db = mongo_client[
    os.getenv("DATABASE_NAME")
]

products_collection = db[
    os.getenv("COLLECTION_NAME")
]


# Sentence Transformer
model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


# Qdrant
qdrant_client = QdrantClient(
    host=os.getenv("QDRANT_HOST"),
    port=int(os.getenv("QDRANT_PORT"))
)


qdrant_collection = "products_vectors"


points = []

batch_size = 100


products = products_collection.find()


for index, product in enumerate(products):

    text = " ".join([
        str(product.get("content", "")),
        str(product.get("metadata", {}).get("category", ""))
    ])


    embedding = model.encode(text)


    point = PointStruct(
        id=index,
        vector=embedding.tolist(),
        payload={
            "content": product.get("content"),
            "metadata": product.get("metadata")
        }
    )


    points.append(point)


    if len(points) == batch_size:

        qdrant_client.upsert(
            collection_name=qdrant_collection,
            points=points
        )

        print(f"Uploaded {index + 1} products")

        points = []


# upload remaining products
if points:
    qdrant_client.upsert(
        collection_name=qdrant_collection,
        points=points
    )


print("Finished uploading all products")