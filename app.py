from flask import Flask
from items import items_bp
from users.routes import users_bp


def create_app():
    app = Flask(__name__)

    # Register blueprints
    app.register_blueprint(items_bp, url_prefix="/api/items")
    app.register_blueprint(users_bp, url_prefix="/api/users")

    return app


if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, port=5000)
