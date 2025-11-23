from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, JSON, Boolean
from sqlalchemy.orm import relationship
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Article(Base):
    __tablename__ = "articles"
    
    id = Column(Integer, primary_key=True, index=True)
    url = Column(String, unique=True, index=True)
    title = Column(String)
    content = Column(Text)
    source = Column(String)
    published_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    chunks = relationship("ArticleChunk", back_populates="article")

class ArticleChunk(Base):
    __tablename__ = "article_chunks"
    
    id = Column(Integer, primary_key=True, index=True)
    article_id = Column(Integer, ForeignKey("articles.id"))
    chunk_index = Column(Integer)
    content = Column(Text)
    chunk_hash = Column(String, index=True)
    
    article = relationship("Article", back_populates="chunks")

class AgentTrace(Base):
    __tablename__ = "agent_traces"
    
    id = Column(Integer, primary_key=True, index=True)
    query = Column(Text)
    plan = Column(JSON)
    actions = Column(JSON)
    response = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)

class IngestionEvent(Base):
    __tablename__ = "ingestion_events"
    
    id = Column(Integer, primary_key=True, index=True)
    source = Column(String)
    status = Column(String)
    details = Column(JSON)
    created_at = Column(DateTime, default=datetime.utcnow)
