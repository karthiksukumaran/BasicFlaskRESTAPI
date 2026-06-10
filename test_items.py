import pytest
from app import create_app
from items import store as item_store


@pytest.fixture(autouse=True)
def reset_items():
    """Reset item store to a clean state before each test."""
    item_store.items.clear()
    item_store.items.extend([
        {"id": 1, "name": "Apple",  "price": 1.20},
        {"id": 2, "name": "Banana", "price": 0.50},
    ])
    item_store.next_id = 3


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()


# ──────────────────────────────────────────────
# GET /api/items/
# ──────────────────────────────────────────────

def test_get_all_items_returns_200(client):
    res = client.get("/api/items/")
    assert res.status_code == 200


def test_get_all_items_returns_list(client):
    res = client.get("/api/items/")
    data = res.get_json()
    assert isinstance(data, list)


def test_get_all_items_returns_seeded_data(client):
    res = client.get("/api/items/")
    data = res.get_json()
    assert len(data) == 2
    assert data[0]["name"] == "Apple"
    assert data[1]["name"] == "Banana"


# ──────────────────────────────────────────────
# GET /api/items/<id>
# ──────────────────────────────────────────────

def test_get_item_returns_200(client):
    res = client.get("/api/items/1")
    assert res.status_code == 200


def test_get_item_returns_correct_item(client):
    res = client.get("/api/items/1")
    data = res.get_json()
    assert data["id"] == 1
    assert data["name"] == "Apple"
    assert data["price"] == 1.20


def test_get_item_not_found_returns_404(client):
    res = client.get("/api/items/999")
    assert res.status_code == 404


def test_get_item_not_found_returns_error_message(client):
    res = client.get("/api/items/999")
    data = res.get_json()
    assert "error" in data


# ──────────────────────────────────────────────
# POST /api/items/
# ──────────────────────────────────────────────

def test_create_item_returns_201(client):
    res = client.post("/api/items/", json={"name": "Cherry", "price": 3.00})
    assert res.status_code == 201


def test_create_item_returns_new_item(client):
    res = client.post("/api/items/", json={"name": "Cherry", "price": 3.00})
    data = res.get_json()
    assert data["name"] == "Cherry"
    assert data["price"] == 3.00
    assert "id" in data


def test_create_item_persists_in_list(client):
    client.post("/api/items/", json={"name": "Cherry", "price": 3.00})
    res = client.get("/api/items/")
    names = [i["name"] for i in res.get_json()]
    assert "Cherry" in names


def test_create_item_missing_name_returns_400(client):
    res = client.post("/api/items/", json={"price": 3.00})
    assert res.status_code == 400


def test_create_item_missing_price_returns_400(client):
    res = client.post("/api/items/", json={"name": "Cherry"})
    assert res.status_code == 400


def test_create_item_empty_body_returns_400(client):
    res = client.post("/api/items/", json={})
    assert res.status_code == 400


def test_create_item_no_body_returns_400(client):
    res = client.post("/api/items/", data="not json",
                      content_type="application/json")
    assert res.status_code == 400


# ──────────────────────────────────────────────
# PUT /api/items/<id>
# ──────────────────────────────────────────────

def test_update_item_returns_200(client):
    res = client.put("/api/items/1", json={"price": 9.99})
    assert res.status_code == 200


def test_update_item_changes_price(client):
    client.put("/api/items/1", json={"price": 9.99})
    res = client.get("/api/items/1")
    assert res.get_json()["price"] == 9.99


def test_update_item_changes_name(client):
    client.put("/api/items/1", json={"name": "Green Apple"})
    res = client.get("/api/items/1")
    assert res.get_json()["name"] == "Green Apple"


def test_update_item_not_found_returns_404(client):
    res = client.put("/api/items/999", json={"price": 9.99})
    assert res.status_code == 404


# ──────────────────────────────────────────────
# DELETE /api/items/<id>
# ──────────────────────────────────────────────

def test_delete_item_returns_200(client):
    res = client.delete("/api/items/1")
    assert res.status_code == 200


def test_delete_item_removes_from_list(client):
    client.delete("/api/items/1")
    res = client.get("/api/items/1")
    assert res.status_code == 404


def test_delete_item_reduces_count(client):
    client.delete("/api/items/1")
    res = client.get("/api/items/")
    assert len(res.get_json()) == 1


def test_delete_item_not_found_returns_404(client):
    res = client.delete("/api/items/999")
    assert res.status_code == 404
