from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    CHROMA_HOST: str = "chroma"
    CHROMA_PORT: int = 8000
    KAFKA_BOOTSTRAP_SERVERS: str = "kafka:29092"
    GEMINI_API_KEY: str
    EMBEDDING_PROVIDER: str = "sentence-transformers"

    class Config:
        env_file = ".env"

settings = Settings()
