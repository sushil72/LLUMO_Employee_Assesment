from pydantic import BaseSettings

class Settings(BaseSettings):
    mongo_uri: str
    database_name: str
    authjwt_secret_key: str = "super-secret-key"

    class Config:
        env_file = ".env"

settings = Settings()
