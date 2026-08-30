from qdrant_client import QdrantClient
from qdrant_client.models import VectorParams, Distance


client = QdrantClient(
    host="localhost",
    port=6333
)


collection_name = "products_vectors"


client.recreate_collection(
    collection_name=collection_name,
    vectors_config=VectorParams(
        size=384,
        distance=Distance.COSINE
    )
)


print("Qdrant collection created successfully")