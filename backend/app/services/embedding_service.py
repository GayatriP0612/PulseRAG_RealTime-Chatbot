from sentence_transformers import SentenceTransformer
from app.config import settings

class EmbeddingService:
    def __init__(self):
        if settings.EMBEDDING_PROVIDER == "sentence-transformers":
            self.model = SentenceTransformer('all-MiniLM-L6-v2')
        else:
            self.model = None

    def embed_query(self, query: str):
        if self.model:
            return self.model.encode(query).tolist()
        # Fallback or Gemini embedding
        return []

    def embed_documents(self, documents: list[str]):
        if self.model:
            return self.model.encode(documents).tolist()
        return []
