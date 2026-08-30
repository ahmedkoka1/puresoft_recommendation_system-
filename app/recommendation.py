from app.qdrant import client, COLLECTION_NAME
from app.embeddings import create_embedding


def recommend_products(
    user_id,
    products,
    model,
    limit=5
):

    recommendations = []

    for product in products:

        prediction = model.predict(
            user_id,
            product
        )

        recommendations.append(
            (
                product,
                prediction.est
            )
        )


    recommendations.sort(
        key=lambda x: x[1],
        reverse=True
    )


    return recommendations[:limit]