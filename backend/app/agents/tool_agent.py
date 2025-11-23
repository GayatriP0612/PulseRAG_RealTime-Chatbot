import requests
from sqlalchemy.orm import Session
from app.chroma_client import ChromaClient
from app.gemini_client import GeminiClient
from app.services.embedding_service import EmbeddingService
from app.models.db_models import AgentTrace
from app.config import settings
import json
from datetime import datetime

class ToolAgent:
    def __init__(self, db: Session, chroma_client: ChromaClient, gemini_client: GeminiClient, embedding_service: EmbeddingService):
        self.db = db
        self.chroma_client = chroma_client
        self.gemini_client = gemini_client
        self.embedding_service = embedding_service

    def execute_plan(self, plan, query: str):
        context = ""
        actions_log = []
        
        for step in plan.plan:
            action = step.action
            params = step.params
            actions_log.append({"action": action, "params": params})

            if action == "retrieve":
                top_k = params.get("top_k", 5)
                query_embedding = self.embedding_service.embed_query(query)
                results = self.chroma_client.query(
                    query_embeddings=[query_embedding],
                    n_results=top_k
                )
                # Flatten results
                if results and results['documents']:
                    docs = results['documents'][0]
                    metadatas = results['metadatas'][0]
                    ids = results['ids'][0]
                    
                    for i, doc in enumerate(docs):
                        source = metadatas[i].get('source', 'Unknown')
                        context += f"[Source: {source}, ID: {ids[i]}]\n{doc}\n\n"

            elif action == "summarize":
                # Summarize the current context
                if context:
                    summary = self.gemini_client.generate_content(f"Summarize the following text:\n{context}")
                    context = f"Summary:\n{summary}\n\n"

            elif action == "fetch_latest":
                # Trigger Kafka producer (mocked)
                # In real app: send message to 'commands' topic
                pass

            elif action == "run_dag":
                # Trigger Airflow
                try:
                    # requests.post(...)
                    pass
                except:
                    pass

        # Log trace
        trace = AgentTrace(
            query=query,
            plan=plan.model_dump(),
            actions=actions_log,
            response="Executed", # The actual response comes from RAG Agent
            created_at=datetime.utcnow()
        )
        self.db.add(trace)
        self.db.commit()
        
        return context
