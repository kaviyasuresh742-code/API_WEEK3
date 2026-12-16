
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app

# In-memory SQLite database shared by all tests
test_engine = create_engine(
    "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
)
TestingSession = sessionmaker(bind=test_engine, autoflush=False)
Base.metadata.create_all(bind=test_engine)


def override_get_db():
    db = TestingSession()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db   # swap the real DB for the test DB
client = TestClient(app)


def test_create_todo():
    response = client.post("/todos", json={"title": "Write tests"})
    assert response.status_code == 201
    body = response.json()
    assert body["title"] == "Write tests" and body["done"] is False and "id" in body


def test_custom_404():
    response = client.get("/todos/9999")
    assert response.status_code == 404
    assert response.json() == {"error": "not_found", "message": "Todo with id 9999 does not exist"}


def test_validation_error_missing_title():
    response = client.post("/todos", json={"done": True})
    assert response.status_code == 422
    assert response.json()["error"] == "validation_error"
    assert response.json()["details"][0]["field"] == "title"


def test_validation_error_empty_title():
    response = client.post("/todos", json={"title": ""})
    assert response.status_code == 422


def test_patch_changes_only_given_field():
    todo = client.post("/todos", json={"title": "Keep title"}).json()
    response = client.patch(f"/todos/{todo['id']}", json={"done": True})
    assert response.json() == {"id": todo["id"], "title": "Keep title", "done": True}


def test_put_replaces_todo():
    todo = client.post("/todos", json={"title": "Old", "done": True}).json()
    response = client.put(f"/todos/{todo['id']}", json={"title": "New"})
    assert response.json() == {"id": todo["id"], "title": "New", "done": False}


def test_delete_then_404():
    todo = client.post("/todos", json={"title": "Delete me"}).json()
    assert client.delete(f"/todos/{todo['id']}").status_code == 204
    assert client.get(f"/todos/{todo['id']}").status_code == 404
