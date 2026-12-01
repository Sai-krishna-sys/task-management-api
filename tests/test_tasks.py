def test_create_task_success(client):
    response = client.post(
        "/tasks",
        json={"title": "Buy groceries", "description": "Milk and eggs", "status": "pending"},
    )
    assert response.status_code == 201
    data = response.json()
    assert data["id"] == 1
    assert data["title"] == "Buy groceries"
    assert data["description"] == "Milk and eggs"
    assert data["status"] == "pending"
    assert "created_at" in data


def test_get_all_tasks_returns_list(client):
    client.post("/tasks", json={"title": "Task A"})
    client.post("/tasks", json={"title": "Task B"})
    response = client.get("/tasks")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 2
    assert {t["title"] for t in data} == {"Task A", "Task B"}


def test_get_all_tasks_empty(client):
    response = client.get("/tasks")
    assert response.status_code == 200
    assert response.json() == []


def test_get_task_by_id(client):
    created = client.post("/tasks", json={"title": "Specific"}).json()
    response = client.get(f"/tasks/{created['id']}")
    assert response.status_code == 200
    assert response.json()["title"] == "Specific"


def test_update_task_success(client):
    created = client.post("/tasks", json={"title": "Old", "status": "pending"}).json()
    response = client.put(
        f"/tasks/{created['id']}",
        json={"title": "New", "description": "updated", "status": "completed"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "New"
    assert data["description"] == "updated"
    assert data["status"] == "completed"


def test_delete_task_success(client):
    created = client.post("/tasks", json={"title": "ToDelete"}).json()
    response = client.delete(f"/tasks/{created['id']}")
    assert response.status_code == 204
    assert client.get(f"/tasks/{created['id']}").status_code == 404


def test_empty_title_rejected(client):
    response = client.post("/tasks", json={"title": ""})
    assert response.status_code == 422


def test_whitespace_title_rejected(client):
    response = client.post("/tasks", json={"title": "   "})
    assert response.status_code == 422


def test_title_too_long_rejected(client):
    response = client.post("/tasks", json={"title": "a" * 121})
    assert response.status_code == 422


def test_description_too_long_rejected(client):
    response = client.post("/tasks", json={"title": "t", "description": "a" * 1001})
    assert response.status_code == 422


def test_invalid_status_rejected(client):
    response = client.post("/tasks", json={"title": "t", "status": "done"})
    assert response.status_code == 422


def test_get_nonexistent_task_404(client):
    assert client.get("/tasks/999").status_code == 404


def test_update_nonexistent_task_404(client):
    assert client.put("/tasks/999", json={"title": "x"}).status_code == 404


def test_delete_nonexistent_task_404(client):
    assert client.delete("/tasks/999").status_code == 404


def test_empty_update_handled(client):
    created = client.post("/tasks", json={"title": "Stable"}).json()
    response = client.put(f"/tasks/{created['id']}", json={})
    assert response.status_code == 200
    assert response.json()["title"] == "Stable"
