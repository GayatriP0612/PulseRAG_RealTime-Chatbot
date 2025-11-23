from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import query, chat, admin, articles
from app.services.db_service import init_db

app = FastAPI(title="Agentic RAG API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize DB
@app.on_event("startup")
def on_startup():
    init_db()

# Routes
app.include_router(query.router, tags=["Query"])
app.include_router(chat.router, tags=["Chat"])
app.include_router(admin.router, prefix="/admin", tags=["Admin"])
app.include_router(articles.router, prefix="/articles", tags=["Articles"])

@app.get("/health")
def health_check():
    return {"status": "healthy"}
