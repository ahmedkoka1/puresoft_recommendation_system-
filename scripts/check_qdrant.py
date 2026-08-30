from qdrant_client import QdrantClient


client = QdrantClient(
    host="localhost",
    port=6333
)


collection_name = "products_vectors"


info = client.get_collection(
    collection_name=collection_name
)


print(info)