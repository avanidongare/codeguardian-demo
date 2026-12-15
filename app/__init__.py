"""Notes service."""

from flask import Flask


def create_app() -> Flask:
    from app.routes import bp

    app = Flask(__name__)
    app.register_blueprint(bp)
    return app
