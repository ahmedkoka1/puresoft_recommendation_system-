from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer


client = QdrantClient(
    host="localhost",
    port=6333
)


model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


query = "قلم روج"


query_vector = model.encode(query).tolist()


results = client.query_points(
    collection_name="products_vectors",
    query=query_vector,
    limit=5
)


for item in results.points:
    print("----------------")
    print("Score:", item.score)
    print(item.payload)