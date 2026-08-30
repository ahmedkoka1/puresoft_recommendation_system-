from pymongo import MongoClient
import pandas as pd
from surprise import SVDpp

client = MongoClient(
    "mongodb://localhost:27117"
)

db = client["recommendation_system"]

collection = db["user_interactions"]


data = list(collection.find())


df = pd.DataFrame(data)


print(df.head())
ratings = df[
    [
        "user_id",
        "product_id",
        "score"
    ]
]
from surprise import Dataset, Reader


reader = Reader(
    rating_scale=(1,5)
)


dataset = Dataset.load_from_df(
    ratings,
    reader
)


trainset = dataset.build_full_trainset()


model = SVDpp()

model.fit(trainset)

print("Model trained")
prediction = model.predict(
    "user_1",
    "95688"
)


print(prediction.est)
def recommend_products(user_id, products, model, n=5):

    predictions=[]

    for product in products:

        score=model.predict(
            user_id,
            product
        ).est

        predictions.append(
            (
                product,
                score
            )
        )


    predictions.sort(
        key=lambda x:x[1],
        reverse=True
    )


    return predictions[:n]
products = df["product_id"].unique()
recommendations = recommend_products(
    "user_1",
    products,
    model
)


print(recommendations)
import os
import joblib


model_path = "app/models/svd_model.pkl"

os.makedirs(
    "app/models",
    exist_ok=True
)


joblib.dump(
    model,
    model_path
)


print("Model saved successfully")