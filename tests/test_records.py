from app.core.config import settings
import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.main import app
from app.database.connection import Base, get_db


# Create a separate in-memory test database.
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


def test_create_record(client):
    response = client.post(
        "/records/",
        json={
            "title": "Test Record",
            "description": "Created using Pytest",
        },
    )

    assert response.status_code == 201
    assert response.json()["title"] == "Test Record"


def test_get_records(client):
    client.post(
        "/records/",
        json={"title": "Record One"},
    )

    response = client.get("/records/")

    assert response.status_code == 200
    assert len(response.json()) == 1


def test_update_record(client):
    create_response = client.post(
        "/records/",
        json={"title": "Original Title"},
    )

    record_id = create_response.json()["id"]

    response = client.put(
        f"/records/{record_id}",
        json={"title": "Updated Title"},
    )

    assert response.status_code == 200
    assert response.json()["title"] == "Updated Title"


def test_delete_record(client):
    create_response = client.post(
        "/records/",
        json={"title": "Delete Me"},
    )

    record_id = create_response.json()["id"]

    response = client.delete(f"/records/{record_id}")

    assert response.status_code == 200

    get_response = client.get(f"/records/{record_id}")

    assert get_response.status_code == 404
