import os

os.environ.setdefault("BRIDGE_API_KEY", "test-bridge-key")
os.environ.setdefault("OPENHANDS_SESSION_API_KEY", "test-openhands-key")

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_is_public_and_reports_bridge_only():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_agent_routes_require_bridge_key():
    response = client.get("/api/agent/health")
    assert response.status_code == 401


def test_invalid_bridge_key_is_rejected():
    response = client.get("/api/agent/health", headers={"X-Bridge-Key": "wrong"})
    assert response.status_code == 401
