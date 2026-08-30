from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    WEBSITE_LINK: str

    MONGO_URI: str
    DATABASE_NAME: str
    COLLECTION_NAME: str

    collection_vector: str
    embedding_model: str


    class Config:
        env_file = ".env"


def get_setting():
    return Settings()