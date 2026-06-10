from flask import Blueprint, jsonify, request
from users import store

users_bp = Blueprint("users", __name__)


@users_bp.route("/", methods=["GET"])
def get_users():
    return jsonify(store.get_all()), 200


@users_bp.route("/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = store.get_by_id(user_id)
    if user is None:
        return jsonify({"error": "User not found"}), 404
    return jsonify(user), 200


@users_bp.route("/", methods=["POST"])
def create_user():
    data = request.get_json()
    if not data or "name" not in data or "email" not in data:
        return jsonify({"error": "name and email are required"}), 400
    user = store.create(data["name"], data["email"])
    return jsonify(user), 201


@users_bp.route("/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    user = store.get_by_id(user_id)
    if user is None:
        return jsonify({"error": "User not found"}), 404
    data = request.get_json()
    updated = store.update(user, data)
    return jsonify(updated), 200


@users_bp.route("/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    user = store.get_by_id(user_id)
    if user is None:
        return jsonify({"error": "User not found"}), 404
    store.delete(user)
    return jsonify({"message": "Deleted"}), 200
