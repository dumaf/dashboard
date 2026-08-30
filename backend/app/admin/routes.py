"""Admin routes — user management for superadmin/admin roles."""

from flask import Blueprint, g, jsonify, request

from app.models.user import get_all_users, get_user_by_id, update_user
from app.rbac.decorators import role_required
from app.utils.activity_logger import log_activity

admin_bp = Blueprint("admin", __name__, url_prefix="/api/admin")


# ── GET /api/admin/users ─────────────────────────────────────────────────────

@admin_bp.route("/users", methods=["GET"])
@role_required(50)  # Admin & Superadmin
def handle_list_users():
    """List all platform users."""
    users = get_all_users()

    role_filter = request.args.get("role")
    status_filter = request.args.get("status")

    if role_filter:
        users = [u for u in users if u.get("role") == role_filter]

    if status_filter:
        if status_filter == "active":
            users = [u for u in users if u.get("is_active")]
        elif status_filter == "suspended":
            users = [u for u in users if not u.get("is_active")]

    return jsonify({"users": users, "count": len(users)}), 200


# ── GET /api/admin/users/<user_id> ───────────────────────────────────────────

@admin_bp.route("/users/<user_id>", methods=["GET"])
@role_required(50)
def handle_get_user(user_id):
    """Get details of a single user."""
    user = get_user_by_id(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify({"user": user}), 200


# ── PUT /api/admin/users/<user_id> ───────────────────────────────────────────

@admin_bp.route("/users/<user_id>", methods=["PUT"])
@role_required(50)
def handle_update_user(user_id):
    """Update a user's role or status."""
    target_user = get_user_by_id(user_id)
    if not target_user:
        return jsonify({"error": "User not found"}), 404

    data = request.get_json(silent=True) or {}

    # Prevent demoting yourself
    current_user = getattr(g, "current_user", {})
    if user_id == current_user.get("id") and "role" in data:
        return jsonify({"error": "You cannot change your own role"}), 400

    # Prevent non-superadmins from promoting to superadmin
    if data.get("role") == "superadmin" and current_user.get("role_level", 0) < 100:
        return jsonify({"error": "Only superadmins can promote to superadmin"}), 403

    try:
        updated = update_user(user_id, **data)
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

    log_activity(
        action="UPDATE_USER",
        user_id=current_user.get("id"),
        user_email=current_user.get("email"),
        detail=f"Updated user {target_user.get('email')}: {data}",
    )

    return jsonify({"message": "User updated", "user": updated}), 200
