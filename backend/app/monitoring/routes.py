"""Monitoring routes — activity logs, login history, stats. Admin only."""

import time
from datetime import datetime, timezone

from flask import Blueprint, jsonify, request

from app.database import get_db
from app.rbac.decorators import role_required
from app.utils.datetime_utils import epoch_to_iso

monitoring_bp = Blueprint("monitoring", __name__, url_prefix="/api/monitoring")

# Logs are retained for 14 days
LOG_RETENTION_DAYS = 14
LOG_RETENTION_SECONDS = LOG_RETENTION_DAYS * 24 * 60 * 60


def _format_log_row(row) -> dict:
    d = dict(row)
    if "timestamp" in d:
        ts = d["timestamp"]
        d["timestamp_epoch"] = ts
        d["timestamp"] = epoch_to_iso(ts)

        # 14-day exodus timer
        expires_at = ts + LOG_RETENTION_SECONDS
        d["expires_at_epoch"] = expires_at
        d["expires_at"] = epoch_to_iso(expires_at)

        now = int(time.time())
        remaining_seconds = max(expires_at - now, 0)
        d["days_remaining"] = round(remaining_seconds / 86400, 1)
        d["exodus_expired"] = remaining_seconds <= 0
    return d


def _purge_expired_logs():
    """Delete activity logs older than 14 days."""
    cutoff = int(time.time()) - LOG_RETENTION_SECONDS
    with get_db() as conn:
        result = conn.execute(
            "DELETE FROM activity_logs WHERE timestamp < ?", (cutoff,)
        )
        return result.rowcount


@monitoring_bp.route("/logs", methods=["GET"])
@role_required(50)
def get_logs():
    """Paginated activity logs with optional filters."""
    user_id = request.args.get("user_id")
    action = request.args.get("action")
    from_date = request.args.get("from_date")
    to_date = request.args.get("to_date")
    page = int(request.args.get("page", 1))
    per_page = min(int(request.args.get("per_page", 50)), 200)
    offset = (page - 1) * per_page

    conditions = []
    params = []

    if user_id:
        conditions.append("user_id = ?")
        params.append(user_id)
    if action:
        conditions.append("action = ?")
        params.append(action)
    if from_date:
        conditions.append("timestamp >= ?")
        params.append(from_date)
    if to_date:
        conditions.append("timestamp <= ?")
        params.append(to_date)

    where = f"WHERE {' AND '.join(conditions)}" if conditions else ""

    with get_db() as conn:
        count_row = conn.execute(
            f"SELECT COUNT(*) as total FROM activity_logs {where}", params
        ).fetchone()
        total = count_row["total"]

        rows = conn.execute(
            f"SELECT * FROM activity_logs {where} ORDER BY timestamp DESC LIMIT ? OFFSET ?",
            params + [per_page, offset],
        ).fetchall()

    return jsonify({
        "logs": [_format_log_row(r) for r in rows],
        "total": total,
        "page": page,
        "per_page": per_page,
        "pages": (total + per_page - 1) // per_page,
    }), 200


@monitoring_bp.route("/logs/user/<user_id>", methods=["GET"])
@role_required(50)
def get_user_logs(user_id):
    """Activity logs for a specific user."""
    page = int(request.args.get("page", 1))
    per_page = min(int(request.args.get("per_page", 50)), 200)
    offset = (page - 1) * per_page

    with get_db() as conn:
        count_row = conn.execute(
            "SELECT COUNT(*) as total FROM activity_logs WHERE user_id = ?",
            (user_id,),
        ).fetchone()
        total = count_row["total"]

        rows = conn.execute(
            "SELECT * FROM activity_logs WHERE user_id = ? ORDER BY timestamp DESC LIMIT ? OFFSET ?",
            (user_id, per_page, offset),
        ).fetchall()

    return jsonify({
        "logs": [_format_log_row(r) for r in rows],
        "total": total,
        "page": page,
        "per_page": per_page,
    }), 200


@monitoring_bp.route("/login-history", methods=["GET"])
@role_required(50)
def get_login_history():
    """Login/logout events across all users."""
    limit = min(int(request.args.get("limit", 100)), 500)

    with get_db() as conn:
        rows = conn.execute(
            "SELECT * FROM activity_logs WHERE action IN (?, ?, ?) ORDER BY timestamp DESC LIMIT ?",
            ("LOGIN", "LOGOUT", "FAILED_LOGIN", limit),
        ).fetchall()

    return jsonify({"events": [_format_log_row(r) for r in rows]}), 200


@monitoring_bp.route("/stats", methods=["GET"])
@role_required(50)
def get_stats():
    """Summary stats: total users, logins today, failed logins today."""
    now_dt = datetime.now(timezone.utc)
    start_of_today = datetime(now_dt.year, now_dt.month, now_dt.day, tzinfo=timezone.utc)
    today_epoch = int(start_of_today.timestamp())

    with get_db() as conn:
        total_users = conn.execute(
            "SELECT COUNT(*) as c FROM users"
        ).fetchone()["c"]

        active_users = conn.execute(
            "SELECT COUNT(*) as c FROM users WHERE is_active = ?", (1,)
        ).fetchone()["c"]

        logins_today = conn.execute(
            "SELECT COUNT(*) as c FROM activity_logs WHERE action = ? AND timestamp >= ?",
            ("LOGIN", today_epoch),
        ).fetchone()["c"]

        failed_today = conn.execute(
            "SELECT COUNT(*) as c FROM activity_logs WHERE action = ? AND timestamp >= ?",
            ("FAILED_LOGIN", today_epoch),
        ).fetchone()["c"]

        total_logs = conn.execute(
            "SELECT COUNT(*) as c FROM activity_logs"
        ).fetchone()["c"]

    return jsonify({
        "total_users": total_users,
        "active_users": active_users,
        "logins_today": logins_today,
        "failed_logins_today": failed_today,
        "total_activity_logs": total_logs,
        "log_retention_days": LOG_RETENTION_DAYS,
    }), 200


@monitoring_bp.route("/purge-expired", methods=["POST"])
@role_required(50)
def purge_expired():
    """Manually purge activity logs past their 14-day retention window."""
    purged = _purge_expired_logs()
    return jsonify({
        "message": f"Purged {purged} expired log entries",
        "purged_count": purged,
        "retention_days": LOG_RETENTION_DAYS,
    }), 200

