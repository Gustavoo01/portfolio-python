from functools import wraps
from flask import request, jsonify, current_app


def require_admin(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        provided = request.headers.get("X-Admin-Password", "")
        expected = current_app.config["ADMIN_PASSWORD"]

        if not provided or provided != expected:
            return jsonify({"error": "unauthorized"}), 401

        return f(*args, **kwargs)

    return decorated
