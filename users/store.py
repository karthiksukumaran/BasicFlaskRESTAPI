users = [
    {"id": 1, "name": "Alice", "email": "alice@example.com"},
    {"id": 2, "name": "Bob",   "email": "bob@example.com"},
]
next_id = 3


def get_all():
    return users


def get_by_id(user_id):
    return next((u for u in users if u["id"] == user_id), None)


def create(name, email):
    global next_id
    user = {"id": next_id, "name": name, "email": email}
    users.append(user)
    next_id += 1
    return user


def update(user, data):
    user.update({k: data[k] for k in ("name", "email") if k in data})
    return user


def delete(user):
    users.remove(user)
