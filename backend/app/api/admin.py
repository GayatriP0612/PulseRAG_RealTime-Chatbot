from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.services.db_service import get_db
from app.models.db_models import Article, AgentTrace
from typing import List

router = APIRouter()

@router.post("/reindex")
def reindex():
    # Trigger Airflow DAG
    # Mocked for now
    return {"status": "Reindexing triggered"}

@router.get("/stats")
def get_stats(db: Session = Depends(get_db)):
    article_count = db.query(Article).count()
    trace_count = db.query(AgentTrace).count()
    return {
        "articles": article_count,
        "agent_traces": trace_count
    }
