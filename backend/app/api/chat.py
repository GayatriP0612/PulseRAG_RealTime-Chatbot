from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from app.services.db_service import get_db
from app.models.pydantic_models import ChatRequest
from app.agents.planner_agent import PlannerAgent
from app.agents.tool_agent import ToolAgent
from app.agents.rag_agent import RAGAgent
from app.gemini_client import GeminiClient
from app.chroma_client import ChromaClient
from app.services.embedding_service import EmbeddingService
import json

router = APIRouter()

def get_gemini_client():
    return GeminiClient()

def get_chroma_client():
    return ChromaClient()

def get_embedding_service():
    return EmbeddingService()

@router.post("/chat")
async def chat_stream(
    request: ChatRequest,
    db: Session = Depends(get_db),
    gemini_client: GeminiClient = Depends(get_gemini_client),
    chroma_client: ChromaClient = Depends(get_chroma_client),
    embedding_service: EmbeddingService = Depends(get_embedding_service)
):
    # 1. Plan
    planner = PlannerAgent(gemini_client)
    plan = planner.plan(request.message)
    
    # 2. Execute Tools
    tool_agent = ToolAgent(db, chroma_client, gemini_client, embedding_service)
    context = tool_agent.execute_plan(plan, request.message)
    
    # 3. Stream Answer
    rag_agent = RAGAgent(gemini_client)
    
    async def event_generator():
        # Send plan first
        yield f"data: {json.dumps({'type': 'plan', 'content': plan.model_dump()})}\n\n"
        
        # Send context preview (optional)
        # yield f"data: {json.dumps({'type': 'context', 'content': context[:200]})}\n\n"
        
        # Stream answer
        for chunk in rag_agent.answer_stream(request.message, context):
            yield f"data: {json.dumps({'type': 'token', 'content': chunk})}\n\n"
            
        yield "data: [DONE]\n\n"

    return StreamingResponse(event_generator(), media_type="text/event-stream")
