"""User CRUD operations — all queries use parameterized ? placeholders."""

import uuid

import bcrypt

from app.database import get_db
from app.utils.datetime_utils import current_epoch_timestamp, epoch_to_iso

# ── Role definitions ─────────────────────────────────────────────────────────

ROLE_LEVELS = {
    "superadmin": 100,
    "admin": 50,
    "teacher": 40,
    "analyst": 25,
    "user": 10,
}

VALID_ROLES = set(ROLE_LEVELS.keys())


def _hash_password(plain: str) -> str:
    return bcrypt.hashpw(plain.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def check_password(plain: str, hashed: str) -> bool:
    return bcrypt.checkpw(plain.encode("utf-8"), hashed.encode("utf-8"))


def _format_timestamps(d: dict | None) -> dict | None:
    if d is None:
        return None
    if "created_at" in d:
        d["created_at_epoch"] = d["created_at"]
        d["created_at"] = epoch_to_iso(d["created_at"])
    if "updated_at" in d:
        d["updated_at_epoch"] = d["updated_at"]
        d["updated_at"] = epoch_to_iso(d["updated_at"])
    return d


def _row_to_dict(row):
    """Convert sqlite3.Row to a plain dict, excluding password_hash."""
    if row is None:
        return None
    d = dict(row)
    d.pop("password_hash", None)
    return _format_timestamps(d)


def _row_to_dict_with_hash(row):
    """Convert sqlite3.Row to dict, keeping password_hash for auth checks."""
    if row is None:
        return None
    d = dict(row)
    return _format_timestamps(d)


# ── CRUD ─────────────────────────────────────────────────────────────────────

def create_user(email: str, full_name: str, password: str, role: str) -> dict:
    """Create a new user. Returns the user dict (without password_hash).

    Raises ValueError if role is invalid or email already exists.
    """
    if role not in VALID_ROLES:
        raise ValueError(f"Invalid role: {role}. Must be one of {VALID_ROLES}")

    user_id = str(uuid.uuid4())
    now = current_epoch_timestamp()
    password_hash = _hash_password(password)
    role_level = ROLE_LEVELS[role]

    with get_db() as conn:
        try:
            conn.execute(
                "INSERT INTO users "
                "(id, email, full_name, role, role_level, password_hash, is_active, created_at, updated_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (user_id, email, full_name, role, role_level, password_hash, 1, now, now),
            )
        except Exception as e:
            if "UNIQUE constraint" in str(e):
                raise ValueError(f"Email already registered: {email}")
            raise

    return {
        "id": user_id,
        "email": email,
        "full_name": full_name,
        "role": role,
        "role_level": role_level,
        "is_active": True,
        "created_at": epoch_to_iso(now),
        "created_at_epoch": now,
        "updated_at": epoch_to_iso(now),
        "updated_at_epoch": now,
    }


def get_user_by_email(email: str) -> dict | None:
    """Fetch user by email, including password_hash for auth checks."""
    with get_db() as conn:
        cursor = conn.execute(
            "SELECT * FROM users WHERE email = ?", (email,)
        )
        return _row_to_dict_with_hash(cursor.fetchone())


def get_user_by_id(user_id: str) -> dict | None:
    """Fetch user by ID, excluding password_hash."""
    with get_db() as conn:
        cursor = conn.execute(
            "SELECT * FROM users WHERE id = ?", (user_id,)
        )
        return _row_to_dict(cursor.fetchone())


def get_all_users() -> list[dict]:
    """Return all users, excluding password hashes."""
    with get_db() as conn:
        cursor = conn.execute(
            "SELECT * FROM users ORDER BY created_at DESC"
        )
        return [_row_to_dict(row) for row in cursor.fetchall()]


def update_user(user_id: str, **fields) -> dict | None:
    """Update user fields. Only specified fields are changed.

    Allowed fields: full_name, role, is_active.
    """
    allowed = {"full_name", "role", "is_active"}
    to_update = {k: v for k, v in fields.items() if k in allowed}

    if not to_update:
        return get_user_by_id(user_id)

    # If role is being changed, update role_level too
    if "role" in to_update:
        role = to_update["role"]
        if role not in VALID_ROLES:
            raise ValueError(f"Invalid role: {role}. Must be one of {VALID_ROLES}")
        to_update["role_level"] = ROLE_LEVELS[role]

    to_update["updated_at"] = current_epoch_timestamp()

    set_clause = ", ".join(f"{k} = ?" for k in to_update)
    values = list(to_update.values()) + [user_id]

    with get_db() as conn:
        conn.execute(
            f"UPDATE users SET {set_clause} WHERE id = ?",
            values,
        )

    return get_user_by_id(user_id)
