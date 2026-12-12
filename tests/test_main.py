from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_and_hello():
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json() == {"status": "UP"}

    hello = client.get("/api/hello")
    assert hello.status_code == 200
    assert "message" in hello.json()
