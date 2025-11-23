from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.services.db_service import get_db
from app.models.pydantic_models import QueryRequest
from app.agents.planner_agent import PlannerAgent
from app.agents.tool_agent import ToolAgent
from app.agents.rag_agent import RAGAgent
from app.gemini_client import GeminiClient
from app.chroma_client import ChromaClient
from app.services.embedding_service import EmbeddingService

router = APIRouter()

# Dependency injection setup
def get_gemini_client():
    return GeminiClient()

def get_chroma_client():
    return ChromaClient()

def get_embedding_service():
    return EmbeddingService()

@router.post("/query")
async def query_agent(
    request: QueryRequest,
    db: Session = Depends(get_db),
    gemini_client: GeminiClient = Depends(get_gemini_client),
    chroma_client: ChromaClient = Depends(get_chroma_client),
    embedding_service: EmbeddingService = Depends(get_embedding_service)
):
    # 1. Plan
    planner = PlannerAgent(gemini_client)
    plan = planner.plan(request.query)
    
    # 2. Execute Tools
    tool_agent = ToolAgent(db, chroma_client, gemini_client, embedding_service)
    context = tool_agent.execute_plan(plan, request.query)
    
    # 3. RAG Answer
    rag_agent = RAGAgent(gemini_client)
    answer = rag_agent.answer(request.query, context)
    
    return {
        "answer": answer,
        "plan": plan,
        "context_preview": context[:500] + "..." if context else None
    }
