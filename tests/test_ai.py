
import pytest
from app.core.config import settings
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database.connection import Base, get_db
from app.routers import ai as ai_router


# Create a separate in-memory database for AI tests.
TEST_DATABASE_URL = "sqlite://"

test_engine = create_engine(
    TEST_DATABASE_URL,
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,
)

TestingSessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=test_engine,
)


# Mock Ollama so tests do not call the real AI model.
async def mock_ask_ollama(question: str) -> str:
    return f"Mock AI answer for: {question}"


# Override the database dependency.
def override_get_db():
    db = TestingSessionLocal()

    try:
        yield db
    finally:
        db.close()


@pytest.fixture
def client(monkeypatch):
    monkeypatch.setattr(settings, "API_KEY", "test-api-key")
    Base.metadata.create_all(bind=test_engine)

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(
    app,
    headers={"X-API-Key": "test-api-key"},
) as test_client:
        yield test_client

    app.dependency_overrides.pop(get_db, None)

    Base.metadata.drop_all(bind=test_engine)


def test_ask_ai(client, monkeypatch):
    monkeypatch.setattr(
        ai_router,
        "ask_ollama",
        mock_ask_ollama,
    )

    response = client.post(
        "/ai/ask",
        json={"question": "What is Python?"},
    )

    assert response.status_code == 201
    assert response.json()["question"] == "What is Python?"
    assert response.json()["answer"] == (
        "Mock AI answer for: What is Python?"
    )


def test_get_ai_history(client):
    response = client.get("/ai/history")

    assert response.status_code == 200
    assert response.json() == []


def test_get_ai_conversation(client, monkeypatch):
    monkeypatch.setattr(
        ai_router,
        "ask_ollama",
        mock_ask_ollama,
    )

    create_response = client.post(
        "/ai/ask",
        json={"question": "Explain AI"},
    )

    conversation_id = create_response.json()["id"]

    response = client.get(
        f"/ai/history/{conversation_id}"
    )

    assert response.status_code == 200
    assert response.json()["question"] == "Explain AI"


def test_get_missing_ai_conversation(client):
    response = client.get("/ai/history/999")

    assert response.status_code == 404
    assert response.json()["detail"] == (
        "AI conversation not found"
    )


def test_delete_ai_conversation(client, monkeypatch):
    monkeypatch.setattr(
        ai_router,
        "ask_ollama",
        mock_ask_ollama,
    )

    create_response = client.post(
        "/ai/ask",
        json={"question": "Delete this conversation"},
    )

    conversation_id = create_response.json()["id"]

    response = client.delete(
        f"/ai/history/{conversation_id}"
    )

    assert response.status_code == 200

    get_response = client.get(
        f"/ai/history/{conversation_id}"
    )

    assert get_response.status_code == 404
