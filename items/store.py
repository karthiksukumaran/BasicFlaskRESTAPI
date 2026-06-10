items = [
    {"id": 1, "name": "Apple",  "price": 1.20},
    {"id": 2, "name": "Banana", "price": 0.50},
]
next_id = 3


def get_all():
    return items


def get_by_id(item_id):
    return next((i for i in items if i["id"] == item_id), None)


def create(name, price):
    global next_id
    item = {"id": next_id, "name": name, "price": price}
    items.append(item)
    next_id += 1
    return item


def update(item, data):
    item.update({k: data[k] for k in ("name", "price") if k in data})
    return item


def delete(item):
    items.remove(item)
