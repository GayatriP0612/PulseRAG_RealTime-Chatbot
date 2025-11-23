from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.services.db_service import get_db
from app.models.db_models import Article
from app.models.pydantic_models import ArticleResponse
from typing import List

router = APIRouter()

@router.get("/recent", response_model=List[ArticleResponse])
def get_recent_articles(limit: int = 10, db: Session = Depends(get_db)):
    articles = db.query(Article).order_by(Article.published_at.desc()).limit(limit).all()
    return articles
