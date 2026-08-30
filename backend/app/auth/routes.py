"""Authentication routes — register, login, logout, refresh, me."""

from flask import Blueprint, g, jsonify, request
from flask_jwt_extended import (
    create_access_token,
    create_refresh_token,
    get_jwt,
    get_jwt_identity,
    jwt_required,
)

from app.extensions import BLOCKLIST
from app.models.user import (
    VALID_ROLES,
    check_password,
    create_user,
    get_user_by_email,
    get_user_by_id,
)
from app.rbac.decorators import role_required
from app.utils.activity_logger import log_activity

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


# ── POST /api/auth/register ─────────────────────────────────────────────────

@auth_bp.route("/register", methods=["POST"])
def register():
    """Create a new user account."""
    data = request.get_json(silent=True) or {}

    email = data.get("email", "").strip().lower()
    full_name = data.get("full_name", "").strip()
    password = data.get("password", "")
    role = data.get("role", "user").strip().lower()

    # Validation
    errors = []
    if not email:
        errors.append("email is required")
    if not full_name:
        errors.append("full_name is required")
    if not password or len(password) < 6:
        errors.append("password must be at least 6 characters")
    if role not in VALID_ROLES:
        errors.append(f"role must be one of: {', '.join(sorted(VALID_ROLES))}")

    if errors:
        return jsonify({"error": "Validation failed", "details": errors}), 400

    try:
        user = create_user(email=email, full_name=full_name, password=password, role=role)
    except ValueError as e:
        return jsonify({"error": str(e)}), 409

    log_activity(
        action="REGISTER",
        user_id=user["id"],
        user_email=user["email"],
        detail=f"Registered as {role}",
    )

    return jsonify({"message": "User registered successfully", "user": user}), 201


# ── POST /api/auth/login ────────────────────────────────────────────────────

@auth_bp.route("/login", methods=["POST"])
def login():
    """Authenticate user and return JWT tokens."""
    data = request.get_json(silent=True) or {}

    email = data.get("email", "").strip().lower()
    password = data.get("password", "")

    if not email or not password:
        return jsonify({"error": "email and password are required"}), 400

    user = get_user_by_email(email)

    if user is None or not check_password(password, user["password_hash"]):
        log_activity(
            action="FAILED_LOGIN",
            user_email=email,
            detail="Invalid credentials",
        )
        return jsonify({"error": "Invalid email or password"}), 401

    if not user.get("is_active"):
        log_activity(
            action="FAILED_LOGIN",
            user_id=user["id"],
            user_email=email,
            detail="Account deactivated",
        )
        return jsonify({"error": "Account is deactivated"}), 403

    access_token = create_access_token(identity=user["id"])
    refresh_token = create_refresh_token(identity=user["id"])

    log_activity(
        action="LOGIN",
        user_id=user["id"],
        user_email=user["email"],
        detail="Login successful",
    )

    # Remove password_hash before returning
    user.pop("password_hash", None)

    return jsonify({
        "message": "Login successful",
        "access_token": access_token,
        "refresh_token": refresh_token,
        "user": user,
    }), 200


# ── POST /api/auth/refresh ──────────────────────────────────────────────────

@auth_bp.route("/refresh", methods=["POST"])
@jwt_required(refresh=True)
def refresh():
    """Issue a new access token using a valid refresh token."""
    user_id = get_jwt_identity()
    access_token = create_access_token(identity=user_id)
    return jsonify({"access_token": access_token}), 200


# ── POST /api/auth/logout ───────────────────────────────────────────────────

@auth_bp.route("/logout", methods=["POST"])
@jwt_required()
def logout():
    """Revoke the current access token."""
    jti = get_jwt()["jti"]
    BLOCKLIST.add(jti)

    user_id = get_jwt_identity()
    user = get_user_by_id(user_id)

    log_activity(
        action="LOGOUT",
        user_id=user_id,
        user_email=user["email"] if user else None,
        detail="Token revoked",
    )

    return jsonify({"message": "Logged out successfully"}), 200


# ── GET /api/auth/me ─────────────────────────────────────────────────────────

@auth_bp.route("/me", methods=["GET"])
@role_required(10)
def me():
    """Return the current authenticated user's profile."""
    return jsonify({"user": g.current_user}), 200
