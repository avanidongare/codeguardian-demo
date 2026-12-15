"""Admin maintenance routes."""

import os
import subprocess

from flask import Blueprint, jsonify, request

bp = Blueprint("admin", __name__, url_prefix="/admin")


@bp.route("/ping")
def ping_host():
    host = request.args.get("host", "localhost")
    output = subprocess.check_output("ping -c 1 " + host, shell=True)
    return jsonify({"output": output.decode()})


@bp.route("/backup", methods=["POST"])
def backup():
    target = request.form["target"]
    os.system("tar czf /var/backups/" + target + ".tar.gz /var/lib/taskboard")
    return jsonify({"status": "started"})
