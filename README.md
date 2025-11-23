# Real-Time Agentic RAG Chatbot

A complete production-minded repository for a real-time RAG system using Gemini API, ChromaDB, Kafka, Airflow, and Next.js.

## Architecture

- **Frontend**: Next.js (React)
- **Backend**: FastAPI (Python)
- **Database**: PostgreSQL (Metadata, Traces), ChromaDB (Vector Store)
- **Message Queue**: Kafka (Ingestion buffer)
- **ETL Orchestration**: Airflow
- **LLM**: Google Gemini API
- **Observability**: Prometheus + Grafana

## Prerequisites

- Docker & Docker Compose
- Google Gemini API Key

## Setup

1. **Clone the repository**
2. **Environment Setup**
   ```bash
   cp .env.sample .env
   # Edit .env and add your GEMINI_API_KEY
   ```
3. **Start the Stack**
   ```bash
   docker-compose up --build -d
   ```
   *Note: The first run might take a while to build images and initialize Airflow.*

4. **Access Services**
   - **Frontend (Chat & Admin)**: [http://localhost:3000](http://localhost:3000)
   - **Backend API Docs**: [http://localhost:8001/docs](http://localhost:8001/docs)
   - **Airflow UI**: [http://localhost:8080](http://localhost:8080) (User: `admin`, Pass: `admin`)
   - **Grafana**: [http://localhost:3001](http://localhost:3001)
   - **Prometheus**: [http://localhost:9090](http://localhost:9090)

## Usage

### Chatting
Go to the frontend and start chatting. The system uses a Planner Agent to decide whether to retrieve documents, summarize, or fetch latest news.

### Ingestion
The `scraper` service runs automatically (mocked for this demo to produce data). You can also trigger manual ingestion via the Admin panel or Airflow DAGs.

## Development

### Directory Structure
- `backend/`: FastAPI application and Agents
- `frontend/`: Next.js application
- `scraper/`: Python scraper service
- `airflow/`: DAGs and configuration
- `observability/`: Prometheus and Grafana config

## Testing
Run tests using:
```bash
docker-compose exec backend pytest
```
"# PulseRAG_RealTime-Chatbot" 
