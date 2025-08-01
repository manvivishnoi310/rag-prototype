# src/config/settings.py

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Required keys
    GEMINI_API_KEY: str
    VECTOR_BACKEND: str = "faiss"
    MODEL_NAME: str = "all-MiniLM-L6-v2"
    CHUNK_SIZE: int = 500
    OVERLAP: int = 100
    CORPUS_PATH: str = "sample_corpus"
    EMBED_MODEL: str = "all-MiniLM-L6-v2"  # or whatever model you're using

    # Optional: Pinecone
    PINECONE_API_KEY: str | None = None
    PINECONE_ENV: str | None = None
    PINECONE_INDEX: str | None = None

    # Optional: Neo4j
    NEO4J_URI: str | None = None
    NEO4J_USERNAME: str | None = None
    NEO4J_PASSWORD: str | None = None

    class Config:
        env_file = ".env"

settings = Settings()
