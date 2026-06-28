from fastapi.testclient import TestClient

from api.main import app

client = TestClient(app)


def test_health():
    assert client.get("/health").json() == {"status": "ok"}


def test_create_and_list_task():
    created = client.post("/tasks", json={"title": "Write the demo"})
    assert created.status_code == 201
    body = created.json()
    assert body["id"] >= 1
    assert body["title"] == "Write the demo"
    assert body["done"] is False

    listing = client.get("/tasks").json()
    assert any(t["title"] == "Write the demo" for t in listing)
