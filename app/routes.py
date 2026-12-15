"""HTTP routes."""

from flask import Blueprint, abort, jsonify, request

from app import db
from app.utils import clean_title

bp = Blueprint("notes", __name__)


@bp.get("/notes/<int:note_id>")
def get_note(note_id: int):
    note = db.find_note(note_id)
    if note is None:
        abort(404)
    return jsonify({"id": note[0], "title": clean_title(note[1]), "body": note[2]})


@bp.get("/notes")
def list_notes():
    owner = request.args.get("owner", "")
    return jsonify([{"id": n[0], "title": n[1]} for n in db.list_notes(owner)])
