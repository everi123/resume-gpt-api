import os
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    GROQ_API_KEY: str
    PDF_PATH: str = "data/myResume.pdf"
    INDEX_PATH: str = "faiss_index"
    
    class Config:
        env_file = ".env"

settings = Settings()
