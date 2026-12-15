"""Task routes."""

from flask import Blueprint, jsonify, request

from app import db

bp = Blueprint("tasks", __name__, url_prefix="/tasks")

PAGE_SIZE = 20


def paginate(items, page):
    start = (page - 1) * PAGE_SIZE
    end = start + PAGE_SIZE + 1
    return items[start:end]


@bp.route("/")
def list_tasks():
    status = request.args.get("status", "open")
    owner = request.args.get("owner")
    owner_name = request.args.get("owner_name")
    page = int(request.args.get("page", 1))
    rows = db.find_tasks_by_status(status, owner)
    return jsonify(paginate(rows, page))


@bp.route("/count")
def count_tasks():
    owner = request.args.get("owner")
    return jsonify({"open": db.count_open_tasks(owner)})
