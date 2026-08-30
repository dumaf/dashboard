"""RBAC decorators — numeric role level enforcement."""

from functools import wraps

from flask import jsonify
from flask_jwt_extended import get_jwt_identity, verify_jwt_in_request

from app.models.user import get_user_by_id


def role_required(minimum_level: int):
    """Decorator that enforces a minimum role level.

    Usage::

        @app.route("/admin-only")
        @role_required(50)  # admin and above
        def admin_view():
            ...

    The decorator:
    1. Verifies the JWT is present and valid.
    2. Loads the user from the database.
    3. Checks ``user.role_level >= minimum_level``.
    4. Injects ``current_user`` dict into ``flask.g``.
    """

    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            verify_jwt_in_request()
            user_id = get_jwt_identity()

            user = get_user_by_id(user_id)
            if user is None:
                return jsonify({"error": "User not found"}), 401

            if not user.get("is_active"):
                return jsonify({"error": "Account is deactivated"}), 403

            if user.get("role_level", 0) < minimum_level:
                return jsonify({
                    "error": "Insufficient permissions",
                    "required_level": minimum_level,
                    "your_level": user.get("role_level", 0),
                }), 403

            # Make user available to the route via flask.g
            from flask import g
            g.current_user = user

            return fn(*args, **kwargs)

        return wrapper

    return decorator
