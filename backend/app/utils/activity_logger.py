"""Append-only activity logger — writes to the activity_logs SQLite table."""

from flask import request

from app.database import get_db
from app.utils.datetime_utils import current_epoch_timestamp


def log_activity(
    action: str,
    user_id: str | None = None,
    user_email: str | None = None,
    detail: str | None = None,
):
    """Record an activity log entry.

    Args:
        action: One of LOGIN, LOGOUT, FAILED_LOGIN, REGISTER, API_ACCESS, etc.
        user_id: The acting user's ID (None for unauthenticated actions).
        user_email: The acting user's email.
        detail: Free-text detail (e.g. "GET /api/malcolm/sessions").
    """
    ip_address = request.remote_addr if request else None
    user_agent = request.headers.get("User-Agent") if request else None
    timestamp = current_epoch_timestamp()

    with get_db() as conn:
        conn.execute(
            "INSERT INTO activity_logs "
            "(user_id, user_email, action, detail, ip_address, user_agent, timestamp) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            (user_id, user_email, action, detail, ip_address, user_agent, timestamp),
        )
