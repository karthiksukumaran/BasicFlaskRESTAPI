# Flask REST API

A learning project — a minimal REST API built with Flask, covering two resources (`items` and `users`) with full CRUD, in-memory storage, Blueprint-based routing, and a pytest test suite.

## Project structure

```
app/
├── app.py              # App factory, blueprint registration
├── items/
│   ├── routes.py       # /api/items endpoints
│   └── store.py        # In-memory items store
├── users/
│   ├── routes.py       # /api/users endpoints
│   └── store.py        # In-memory users store
├── test_items.py       # 22 tests for items endpoints
├── test_users.py       # 22 tests for users endpoints
└── requirements.txt
```

## Setup

```bash
python -m venv myenv
source myenv/bin/activate      # Windows: myenv\Scripts\activate
pip install -r requirements.txt
```

## Running the server

```bash
python app.py
```

Server starts at `http://localhost:5000`.

## API endpoints

### Items — `/api/items/`

| Method | Path              | Body                          | Description    |
|--------|-------------------|-------------------------------|----------------|
| GET    | `/api/items/`     |                               | List all items |
| GET    | `/api/items/<id>` |                               | Get item by id |
| POST   | `/api/items/`     | `{"name": str, "price": num}` | Create item    |
| PUT    | `/api/items/<id>` | `{"name": str, "price": num}` | Update item    |
| DELETE | `/api/items/<id>` |                               | Delete item    |

Item shape: `{"id": 1, "name": "Apple", "price": 1.20}`

### Users — `/api/users/`

| Method | Path              | Body                          | Description    |
|--------|-------------------|-------------------------------|----------------|
| GET    | `/api/users/`     |                               | List all users |
| GET    | `/api/users/<id>` |                               | Get user by id |
| POST   | `/api/users/`     | `{"name": str, "email": str}` | Create user    |
| PUT    | `/api/users/<id>` | `{"name": str, "email": str}` | Update user    |
| DELETE | `/api/users/<id>` |                               | Delete user    |

User shape: `{"id": 1, "name": "Alice", "email": "alice@example.com"}`

### Error responses

- `400` — missing required fields on create
- `404` — resource not found

## Running tests

```bash
pytest -v                         # run all 44 tests
pytest --cov=. --cov-report=term  # with coverage
```
