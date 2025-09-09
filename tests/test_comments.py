from app.models import Task

def test_create_comment_success(client, db):
    task = Task.query.first()
    resp = client.post(f"/api/tasks/{task.id}/comments", json={"body": "Hello world", "author": "Alice"})
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["body"] == "Hello world"
    assert data["author"] == "Alice"
    assert data["task_id"] == task.id

def test_create_comment_missing_body(client, db):
    task = Task.query.first()
    resp = client.post(f"/api/tasks/{task.id}/comments", json={"author": "Bob"})
    assert resp.status_code == 400
    data = resp.get_json()
    assert "errors" in data

def test_create_comment_task_not_found(client):
    resp = client.post("/api/tasks/9999/comments", json={"body": "x"})
    assert resp.status_code == 404

def test_list_comments(client, db):
    task = Task.query.first()
    client.post(f"/api/tasks/{task.id}/comments", json={"body": "C1"})
    client.post(f"/api/tasks/{task.id}/comments", json={"body": "C2"})
    resp = client.get(f"/api/tasks/{task.id}/comments")
    assert resp.status_code == 200
    data = resp.get_json()
    assert isinstance(data, list)
    assert len(data) == 2
    assert data[0]["body"] == "C1"

def test_get_comment(client, db):
    task = Task.query.first()
    create = client.post(f"/api/tasks/{task.id}/comments", json={"body": "single"})
    cid = create.get_json()["id"]
    resp = client.get(f"/api/comments/{cid}")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["id"] == cid

def test_update_comment(client, db):
    task = Task.query.first()
    create = client.post(f"/api/tasks/{task.id}/comments", json={"body": "before", "author": "X"})
    cid = create.get_json()["id"]
    resp = client.put(f"/api/comments/{cid}", json={"body": "after", "author": "Y"})
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["body"] == "after"
    assert data["author"] == "Y"

def test_update_comment_not_found(client):
    resp = client.put("/api/comments/9999", json={"body": "nope"})
    assert resp.status_code == 404

def test_delete_comment(client, db):
    task = Task.query.first()
    create = client.post(f"/api/tasks/{task.id}/comments", json={"body": "to delete"})
    cid = create.get_json()["id"]
    resp = client.delete(f"/api/comments/{cid}")
    assert resp.status_code == 200
    resp2 = client.get(f"/api/comments/{cid}")
    assert resp2.status_code == 404

def test_delete_comment_not_found(client):
    resp = client.delete("/api/comments/9999")
    assert resp.status_code == 404
