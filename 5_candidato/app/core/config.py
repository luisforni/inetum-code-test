import os

class Settings:
    PROJECT_NAME: str = "Inetum Tech Test - FastAPI"
    DATABASE_URL: str = os.getenv("DATABASE_URL", "candidatos.db")

settings = Settings()