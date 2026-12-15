"""Taskboard: a small task tracking web app."""

from flask import Flask

from app.config import SECRET_KEY
from app.routes import admin, tasks, users


def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = SECRET_KEY
    app.register_blueprint(users.bp)
    app.register_blueprint(tasks.bp)
    app.register_blueprint(admin.bp)
    return app
