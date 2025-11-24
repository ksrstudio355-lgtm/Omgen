"""
Application Configuration
"""
from pydantic_settings import BaseSettings
from typing import List
import os

class Settings(BaseSettings):
    # API Settings
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    DEBUG: bool = False

    # Database
    DATABASE_URL: str

    # Redis
    REDIS_URL: str

    # Celery
    CELERY_BROKER_URL: str
    CELERY_RESULT_BACKEND: str

    # Security
    SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    # AI Models
    HUGGINGFACE_TOKEN: str = ""
    MODEL_CACHE_DIR: str = "/app/models"

    # Vector Database
    VECTOR_DB_TYPE: str = "faiss"  # faiss, pinecone, weaviate
    FAISS_INDEX_PATH: str = "/app/data/faiss_index"
    PINECONE_API_KEY: str = ""
    PINECONE_ENVIRONMENT: str = ""
    PINECONE_INDEX_NAME: str = ""

    # Video Processing
    VIDEO_STORAGE_PATH: str = "/app/media/videos"
    MAX_VIDEO_LENGTH: int = 300
    FRAME_RATE: int = 24
    VIDEO_RESOLUTION: str = "1024x576"

    # CORS
    ALLOWED_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:8000"]

    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
