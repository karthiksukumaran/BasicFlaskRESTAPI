from flask import Blueprint, jsonify, request
from items import store

items_bp = Blueprint("items", __name__)


@items_bp.route("/", methods=["GET"])
def get_items():
    return jsonify(store.get_all()), 200


@items_bp.route("/<int:item_id>", methods=["GET"])
def get_item(item_id):
    item = store.get_by_id(item_id)
    if item is None:
        return jsonify({"error": "Item not found"}), 404
    return jsonify(item), 200


@items_bp.route("/", methods=["POST"])
def create_item():
    data = request.get_json()
    if not data or "name" not in data or "price" not in data:
        return jsonify({"error": "name and price are required"}), 400
    item = store.create(data["name"], data["price"])
    return jsonify(item), 201


@items_bp.route("/<int:item_id>", methods=["PUT"])
def update_item(item_id):
    item = store.get_by_id(item_id)
    if item is None:
        return jsonify({"error": "Item not found"}), 404
    data = request.get_json()
    updated = store.update(item, data)
    return jsonify(updated), 200


@items_bp.route("/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    item = store.get_by_id(item_id)
    if item is None:
        return jsonify({"error": "Item not found"}), 404
    store.delete(item)
    return jsonify({"message": "Deleted"}), 200
