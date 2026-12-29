"""Tests for the health check endpoint."""

# TestClient sends fake HTTP requests straight to the app, without a server.
from fastapi.testclient import TestClient

# Import the application object we want to test.
from app.main import app


# One client for the tests in this file.
client = TestClient(app)


def test_health_returns_ok():
    """The health endpoint answers with status 200 and {"status": "ok"}."""
    response = client.get("/health")

    # 200 means "OK" in HTTP.
    assert response.status_code == 200
    # .json() turns the response body back into a Python dictionary.
    assert response.json() == {"status": "ok"}