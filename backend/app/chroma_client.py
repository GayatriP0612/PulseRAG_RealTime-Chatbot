import chromadb
from chromadb.config import Settings
from app.config import settings

class ChromaClient:
    def __init__(self):
        self.client = chromadb.HttpClient(
            host=settings.CHROMA_HOST,
            port=settings.CHROMA_PORT
        )
        self.collection = self.client.get_or_create_collection(name="articles_v1")

    def add_documents(self, documents, metadatas, ids, embeddings=None):
        self.collection.add(
            documents=documents,
            metadatas=metadatas,
            ids=ids,
            embeddings=embeddings
        )

    def query(self, query_embeddings, n_results=5, where=None):
        return self.collection.query(
            query_embeddings=query_embeddings,
            n_results=n_results,
            where=where
        )
