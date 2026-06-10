import pytest
from app import create_app
from users import store as user_store


@pytest.fixture(autouse=True)
def reset_users():
    """Reset user store to a clean state before each test."""
    user_store.users.clear()
    user_store.users.extend([
        {"id": 1, "name": "Alice", "email": "alice@example.com"},
        {"id": 2, "name": "Bob",   "email": "bob@example.com"},
    ])
    user_store.next_id = 3


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()


# ──────────────────────────────────────────────
# GET /api/users/
# ──────────────────────────────────────────────

def test_get_all_users_returns_200(client):
    res = client.get("/api/users/")
    assert res.status_code == 200


def test_get_all_users_returns_list(client):
    res = client.get("/api/users/")
    assert isinstance(res.get_json(), list)


def test_get_all_users_returns_seeded_data(client):
    data = client.get("/api/users/").get_json()
    assert len(data) == 2
    assert data[0]["name"] == "Alice"
    assert data[1]["name"] == "Bob"


# ──────────────────────────────────────────────
# GET /api/users/<id>
# ──────────────────────────────────────────────

def test_get_user_returns_200(client):
    res = client.get("/api/users/1")
    assert res.status_code == 200


def test_get_user_returns_correct_user(client):
    data = client.get("/api/users/1").get_json()
    assert data["id"] == 1
    assert data["name"] == "Alice"
    assert data["email"] == "alice@example.com"


def test_get_user_not_found_returns_404(client):
    res = client.get("/api/users/999")
    assert res.status_code == 404


def test_get_user_not_found_returns_error_message(client):
    data = client.get("/api/users/999").get_json()
    assert "error" in data


# ──────────────────────────────────────────────
# POST /api/users/
# ──────────────────────────────────────────────

def test_create_user_returns_201(client):
    res = client.post("/api/users/", json={"name": "Charlie", "email": "charlie@example.com"})
    assert res.status_code == 201


def test_create_user_returns_new_user(client):
    res = client.post("/api/users/", json={"name": "Charlie", "email": "charlie@example.com"})
    data = res.get_json()
    assert data["name"] == "Charlie"
    assert data["email"] == "charlie@example.com"
    assert "id" in data


def test_create_user_persists_in_list(client):
    client.post("/api/users/", json={"name": "Charlie", "email": "charlie@example.com"})
    names = [u["name"] for u in client.get("/api/users/").get_json()]
    assert "Charlie" in names


def test_create_user_missing_name_returns_400(client):
    res = client.post("/api/users/", json={"email": "charlie@example.com"})
    assert res.status_code == 400


def test_create_user_missing_email_returns_400(client):
    res = client.post("/api/users/", json={"name": "Charlie"})
    assert res.status_code == 400


def test_create_user_empty_body_returns_400(client):
    res = client.post("/api/users/", json={})
    assert res.status_code == 400


def test_create_user_no_body_returns_400(client):
    res = client.post("/api/users/", data="not json",
                      content_type="application/json")
    assert res.status_code == 400


# ──────────────────────────────────────────────
# PUT /api/users/<id>
# ──────────────────────────────────────────────

def test_update_user_returns_200(client):
    res = client.put("/api/users/1", json={"email": "newalice@example.com"})
    assert res.status_code == 200


def test_update_user_changes_email(client):
    client.put("/api/users/1", json={"email": "newalice@example.com"})
    data = client.get("/api/users/1").get_json()
    assert data["email"] == "newalice@example.com"


def test_update_user_changes_name(client):
    client.put("/api/users/1", json={"name": "Alice Smith"})
    data = client.get("/api/users/1").get_json()
    assert data["name"] == "Alice Smith"


def test_update_user_not_found_returns_404(client):
    res = client.put("/api/users/999", json={"name": "Ghost"})
    assert res.status_code == 404


# ──────────────────────────────────────────────
# DELETE /api/users/<id>
# ──────────────────────────────────────────────

def test_delete_user_returns_200(client):
    res = client.delete("/api/users/1")
    assert res.status_code == 200


def test_delete_user_removes_from_list(client):
    client.delete("/api/users/1")
    assert client.get("/api/users/1").status_code == 404


def test_delete_user_reduces_count(client):
    client.delete("/api/users/1")
    assert len(client.get("/api/users/").get_json()) == 1


def test_delete_user_not_found_returns_404(client):
    res = client.delete("/api/users/999")
    assert res.status_code == 404
