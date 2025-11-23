from pydantic import BaseModel
from typing import List, Optional, Dict, Any
from datetime import datetime

class QueryRequest(BaseModel):
    query: str

class ChatRequest(BaseModel):
    message: str
    history: List[Dict[str, str]] = []

class PlanAction(BaseModel):
    action: str
    params: Dict[str, Any]

class Plan(BaseModel):
    plan: List[PlanAction]
    reasoning: str

class ArticleResponse(BaseModel):
    id: int
    title: str
    url: str
    published_at: Optional[datetime]
    source: str

    class Config:
        from_attributes = True
