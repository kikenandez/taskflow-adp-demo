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


def test_toggle_task_done():
    created = client.post("/tasks", json={"title": "Toggle me"}).json()
    task_id = created["id"]
    assert created["done"] is False

    patched = client.patch(f"/tasks/{task_id}", json={"done": True})
    assert patched.status_code == 200
    body = patched.json()
    assert body["done"] is True
    # Immutable fields are preserved across the toggle.
    assert body["id"] == task_id
    assert body["title"] == "Toggle me"
    assert body["created_at"] == created["created_at"]

    flipped = client.patch(f"/tasks/{task_id}", json={"done": False})
    assert flipped.status_code == 200
    assert flipped.json()["done"] is False


def test_toggle_missing_task_404():
    resp = client.patch("/tasks/9999", json={"done": True})
    assert resp.status_code == 404


def test_delete_task():
    created = client.post("/tasks", json={"title": "Delete me"}).json()
    task_id = created["id"]

    deleted = client.delete(f"/tasks/{task_id}")
    assert deleted.status_code == 204
    assert deleted.content == b""

    listing = client.get("/tasks").json()
    assert all(t["id"] != task_id for t in listing)


def test_delete_missing_task_404():
    resp = client.delete("/tasks/9999")
    assert resp.status_code == 404
