"""Malcolm query routes — proxies to Malcolm's /mapi/* and /arkime/api/* endpoints."""

from flask import Blueprint, g, jsonify, request

from app.malcolm import service as malcolm
from app.rbac.decorators import role_required
from app.utils.activity_logger import log_activity

malcolm_bp = Blueprint("malcolm", __name__, url_prefix="/api/malcolm")


def _log_malcolm_access(endpoint: str):
    """Log a Malcolm API access to activity_logs."""
    user = getattr(g, "current_user", None)
    log_activity(
        action="API_ACCESS",
        user_id=user["id"] if user else None,
        user_email=user["email"] if user else None,
        detail=f"{request.method} /api/malcolm/{endpoint}",
    )


def _handle_malcolm_error(e, endpoint: str):
    """Return a consistent error response for Malcolm API failures."""
    import requests as req_lib

    if isinstance(e, req_lib.exceptions.ConnectionError):
        return jsonify({
            "error": "Cannot connect to Malcolm",
            "detail": str(e),
            "endpoint": endpoint,
        }), 502
    if isinstance(e, req_lib.exceptions.Timeout):
        return jsonify({
            "error": "Malcolm request timed out",
            "endpoint": endpoint,
        }), 504
    if isinstance(e, req_lib.exceptions.HTTPError):
        return jsonify({
            "error": "Malcolm returned an error",
            "status_code": e.response.status_code if e.response else None,
            "detail": e.response.text[:500] if e.response else str(e),
            "endpoint": endpoint,
        }), 502
    return jsonify({
        "error": "Unexpected error querying Malcolm",
        "detail": str(e),
        "endpoint": endpoint,
    }), 500


# ═════════════════════════════════════════════════════════════════════════════
#  Malcolm /mapi/* proxies
# ═════════════════════════════════════════════════════════════════════════════

@malcolm_bp.route("/ping", methods=["GET"])
@role_required(10)
def get_ping():
    _log_malcolm_access("ping")
    try:
        return jsonify(malcolm.ping()), 200
    except Exception as e:
        return _handle_malcolm_error(e, "ping")


@malcolm_bp.route("/ready", methods=["GET"])
@role_required(10)
def get_ready():
    _log_malcolm_access("ready")
    try:
        return jsonify(malcolm.ready()), 200
    except Exception as e:
        return _handle_malcolm_error(e, "ready")


@malcolm_bp.route("/version", methods=["GET"])
@role_required(10)
def get_version():
    _log_malcolm_access("version")
    try:
        return jsonify(malcolm.version()), 200
    except Exception as e:
        return _handle_malcolm_error(e, "version")


@malcolm_bp.route("/indices", methods=["GET"])
@role_required(25)
def get_indices():
    _log_malcolm_access("indices")
    try:
        return jsonify(malcolm.indices()), 200
    except Exception as e:
        return _handle_malcolm_error(e, "indices")


@malcolm_bp.route("/ingest-stats", methods=["GET"])
@role_required(25)
def get_ingest_stats():
    _log_malcolm_access("ingest-stats")
    try:
        return jsonify(malcolm.ingest_stats()), 200
    except Exception as e:
        return _handle_malcolm_error(e, "ingest-stats")


@malcolm_bp.route("/fields", methods=["GET"])
@role_required(10)
def get_fields():
    _log_malcolm_access("fields")
    try:
        return jsonify(malcolm.fields_mapi()), 200
    except Exception as e:
        return _handle_malcolm_error(e, "fields")


@malcolm_bp.route("/document", methods=["POST"])
@role_required(25)
def post_document():
    """Document lookup — POST body with limit, from, to, filter."""
    _log_malcolm_access("document")
    body = request.get_json(silent=True) or {}
    try:
        return jsonify(malcolm.document_lookup(body)), 200
    except Exception as e:
        return _handle_malcolm_error(e, "document")


@malcolm_bp.route("/agg/<path:field_names>", methods=["GET", "POST"])
@role_required(25)
def get_aggregation(field_names):
    """Field aggregation — comma-separated field names in URL path.

    Query params: limit, from, to.
    POST body: filter dict.
    """
    _log_malcolm_access(f"agg/{field_names}")
    params = {
        k: v for k, v in request.args.items()
        if k in ("limit", "from", "to")
    }
    body = request.get_json(silent=True) if request.method == "POST" else None
    try:
        return jsonify(malcolm.aggregation(field_names, params=params, body=body)), 200
    except Exception as e:
        return _handle_malcolm_error(e, f"agg/{field_names}")


# ═════════════════════════════════════════════════════════════════════════════
#  Arkime Viewer API via /arkime/api/* proxies
# ═════════════════════════════════════════════════════════════════════════════

@malcolm_bp.route("/sessions", methods=["GET", "POST"])
@role_required(25)
def get_sessions():
    """Proxy to /arkime/api/sessions — SessionsQuery params forwarded."""
    _log_malcolm_access("sessions")
    params = dict(request.args)
    try:
        return jsonify(malcolm.arkime_sessions(params=params)), 200
    except Exception as e:
        return _handle_malcolm_error(e, "sessions")


@malcolm_bp.route("/connections", methods=["GET", "POST"])
@role_required(25)
def get_connections():
    """Proxy to /arkime/api/connections — network connection graph."""
    _log_malcolm_access("connections")
    params = dict(request.args)
    try:
        return jsonify(malcolm.arkime_connections(params=params)), 200
    except Exception as e:
        return _handle_malcolm_error(e, "connections")


@malcolm_bp.route("/spiview", methods=["GET", "POST"])
@role_required(25)
def get_spiview():
    """Proxy to /arkime/api/spiview — SPI field value counts."""
    _log_malcolm_access("spiview")
    params = dict(request.args)
    try:
        return jsonify(malcolm.arkime_spiview(params=params)), 200
    except Exception as e:
        return _handle_malcolm_error(e, "spiview")


@malcolm_bp.route("/spigraph", methods=["GET", "POST"])
@role_required(25)
def get_spigraph():
    """Proxy to /arkime/api/spigraph — field values with graph data."""
    _log_malcolm_access("spigraph")
    params = dict(request.args)
    try:
        return jsonify(malcolm.arkime_spigraph(params=params)), 200
    except Exception as e:
        return _handle_malcolm_error(e, "spigraph")


@malcolm_bp.route("/unique", methods=["GET", "POST"])
@role_required(25)
def get_unique():
    """Proxy to /arkime/api/unique — unique values for a field."""
    _log_malcolm_access("unique")
    params = dict(request.args)
    try:
        return jsonify(malcolm.arkime_unique(params=params)), 200
    except Exception as e:
        return _handle_malcolm_error(e, "unique")


@malcolm_bp.route("/session/<session_id>", methods=["GET"])
@role_required(25)
def get_session_detail(session_id):
    """Proxy to /arkime/api/session/<id> — single session detail."""
    _log_malcolm_access(f"session/{session_id}")
    try:
        return jsonify(malcolm.arkime_session_detail(session_id)), 200
    except Exception as e:
        return _handle_malcolm_error(e, f"session/{session_id}")


@malcolm_bp.route("/eshealth", methods=["GET"])
@role_required(10)
def get_eshealth():
    """Proxy to /arkime/api/eshealth — OpenSearch cluster health."""
    _log_malcolm_access("eshealth")
    try:
        return jsonify(malcolm.arkime_eshealth()), 200
    except Exception as e:
        return _handle_malcolm_error(e, "eshealth")


@malcolm_bp.route("/stats", methods=["GET"])
@role_required(25)
def get_stats():
    """Proxy to /arkime/api/stats — node stats."""
    _log_malcolm_access("stats")
    params = dict(request.args)
    try:
        return jsonify(malcolm.arkime_stats(params=params)), 200
    except Exception as e:
        return _handle_malcolm_error(e, "stats")


@malcolm_bp.route("/esindices", methods=["GET"])
@role_required(25)
def get_esindices():
    """Proxy to /arkime/api/esindices — OpenSearch index list."""
    _log_malcolm_access("esindices")
    params = dict(request.args)
    try:
        return jsonify(malcolm.arkime_esindices(params=params)), 200
    except Exception as e:
        return _handle_malcolm_error(e, "esindices")
