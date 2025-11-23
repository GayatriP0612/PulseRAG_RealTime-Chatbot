from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_query_endpoint_mocked():
    # This would require mocking the dependencies (Gemini, Chroma, DB)
    # For now, we just test that the endpoint exists and handles auth/validation if any
    # Since we don't have auth on /query yet, we can try a bad request
    response = client.post("/query", json={})
    assert response.status_code == 422 # Validation error
