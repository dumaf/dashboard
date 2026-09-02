"""Dashboard routes — DQL Malcolm/OpenSearch custom visualization management."""

from flask import Blueprint, g, jsonify, request

from app.models.dashboard import (
    create_dashboard_widget,
    delete_dashboard,
    execute_dql_query,
    get_dashboard_by_id,
    get_opensearch_indices,
    list_dashboards,
    toggle_dashboard_visibility,
    update_dashboard,
)
from app.dql import validate_dql, explain_dql
from app.rbac.decorators import role_required
from app.utils.activity_logger import log_activity

dashboards_bp = Blueprint("dashboards", __name__, url_prefix="/api/dashboards")


# ── GET /api/dashboards ──────────────────────────────────────────────────────

@dashboards_bp.route("", methods=["GET"])
@role_required(25)  # Analyst (25) & Admin (50) & Superadmin (100)
def handle_list_dashboards():
    """List custom dashboard widgets."""
    user = getattr(g, "current_user", {})
    user_level = user.get("role_level", 10)

    # Admins (50+) can see hidden widgets; Analysts (25) only see visible ones
    include_hidden = user_level >= 50
    widgets = list_dashboards(include_hidden=include_hidden)

    # Automatically execute DQL queries to return fresh chart buckets
    for widget in widgets:
        query_res = execute_dql_query(
            dql_query=widget.get("dql_query", ""),
            target_field=widget.get("target_field", "source.ip"),
            index_pattern=widget.get("index_pattern", "arkime-sessions-*"),
            time_range=widget.get("time_range", "24h"),
        )
        widget["query_data"] = query_res

    return jsonify({"dashboards": widgets, "count": len(widgets)}), 200


# ── POST /api/dashboards ─────────────────────────────────────────────────────

@dashboards_bp.route("", methods=["POST"])
@role_required(50)  # Admin & Superadmin only
def handle_create_dashboard():
    """Create a new DQL visualization widget."""
    data = request.get_json(silent=True) or {}

    title = data.get("title", "").strip()
    dql_query = data.get("dql_query", "").strip()
    chart_type = data.get("chart_type", "bar").strip()
    target_field = data.get("target_field", "source.ip").strip()
    description = data.get("description", "").strip()
    index_pattern = data.get("index_pattern", "arkime-sessions-*").strip()
    time_range = data.get("time_range", "24h").strip()
    is_visible = data.get("is_visible", True)

    errors = []
    if not title:
        errors.append("title is required")
    if not dql_query:
        errors.append("dql_query is required")

    # Validate DQL syntax
    if dql_query:
        is_valid, syntax_err = validate_dql(dql_query)
        if not is_valid:
            errors.append(f"Invalid DQL syntax: {syntax_err}")

    if errors:
        return jsonify({"error": "Validation failed", "details": errors}), 400

    user = getattr(g, "current_user", {})
    widget = create_dashboard_widget(
        title=title,
        dql_query=dql_query,
        chart_type=chart_type,
        target_field=target_field,
        created_by=user.get("id"),
        description=description,
        index_pattern=index_pattern,
        time_range=time_range,
        is_visible=is_visible,
    )

    log_activity(
        action="CREATE_DASHBOARD_WIDGET",
        user_id=user.get("id"),
        user_email=user.get("email"),
        detail=f"Created DQL visualization '{title}' for index '{index_pattern}'",
    )

    return jsonify({"message": "Dashboard widget created", "dashboard": widget}), 201


# ── GET /api/dashboards/<id> ─────────────────────────────────────────────────

@dashboards_bp.route("/<dashboard_id>", methods=["GET"])
@role_required(25)
def handle_get_dashboard(dashboard_id):
    """Get single widget detail and execute query."""
    widget = get_dashboard_by_id(dashboard_id)
    if not widget:
        return jsonify({"error": "Dashboard widget not found"}), 404

    user = getattr(g, "current_user", {})
    if not widget["is_visible"] and user.get("role_level", 0) < 50:
        return jsonify({"error": "Dashboard widget is currently hidden"}), 403

    query_res = execute_dql_query(
        dql_query=widget.get("dql_query", ""),
        target_field=widget.get("target_field", "source.ip"),
        index_pattern=widget.get("index_pattern", "arkime-sessions-*"),
        time_range=widget.get("time_range", "24h"),
    )
    widget["query_data"] = query_res

    return jsonify({"dashboard": widget}), 200


# ── PUT /api/dashboards/<id> ─────────────────────────────────────────────────

@dashboards_bp.route("/<dashboard_id>", methods=["PUT"])
@role_required(50)
def handle_update_dashboard(dashboard_id):
    """Update a dashboard widget configuration."""
    widget = get_dashboard_by_id(dashboard_id)
    if not widget:
        return jsonify({"error": "Dashboard widget not found"}), 404

    data = request.get_json(silent=True) or {}
    updated = update_dashboard(dashboard_id, **data)

    user = getattr(g, "current_user", {})
    log_activity(
        action="UPDATE_DASHBOARD_WIDGET",
        user_id=user.get("id"),
        user_email=user.get("email"),
        detail=f"Updated DQL widget '{widget['title']}'",
    )

    return jsonify({"message": "Dashboard widget updated", "dashboard": updated}), 200


# ── PATCH /api/dashboards/<id>/toggle-visibility ─────────────────────────────

@dashboards_bp.route("/<dashboard_id>/toggle-visibility", methods=["PATCH"])
@role_required(50)  # Admin & Superadmin only
def handle_toggle_visibility(dashboard_id):
    """Toggle visibility state of a widget card for Analysts."""
    data = request.get_json(silent=True) or {}
    explicit_state = data.get("is_visible")

    updated = toggle_dashboard_visibility(dashboard_id, is_visible=explicit_state)
    if not updated:
        return jsonify({"error": "Dashboard widget not found"}), 404

    user = getattr(g, "current_user", {})
    state_str = "Visible" if updated["is_visible"] else "Hidden"
    log_activity(
        action="TOGGLE_DASHBOARD_VISIBILITY",
        user_id=user.get("id"),
        user_email=user.get("email"),
        detail=f"Set DQL widget '{updated['title']}' visibility to {state_str}",
    )

    return jsonify({"message": f"Dashboard widget is now {state_str}", "dashboard": updated}), 200


# ── DELETE /api/dashboards/<id> ──────────────────────────────────────────────

@dashboards_bp.route("/<dashboard_id>", methods=["DELETE"])
@role_required(50)
def handle_delete_dashboard(dashboard_id):
    """Delete a dashboard widget."""
    widget = get_dashboard_by_id(dashboard_id)
    if not widget:
        return jsonify({"error": "Dashboard widget not found"}), 404

    success = delete_dashboard(dashboard_id)
    if not success:
        return jsonify({"error": "Failed to delete dashboard"}), 500

    user = getattr(g, "current_user", {})
    log_activity(
        action="DELETE_DASHBOARD_WIDGET",
        user_id=user.get("id"),
        user_email=user.get("email"),
        detail=f"Deleted DQL widget '{widget['title']}'",
    )

    return jsonify({"message": "Dashboard widget deleted"}), 200


# ── POST /api/dashboards/query ──────────────────────────────────────────────

@dashboards_bp.route("/query", methods=["POST"])
@role_required(25)
def handle_ad_hoc_query():
    """Execute live ad-hoc DQL query against Malcolm/OpenSearch."""
    data = request.get_json(silent=True) or {}
    dql_query = data.get("dql_query", "").strip()
    target_field = data.get("target_field", "source.ip").strip()
    index_pattern = data.get("index_pattern", "arkime-sessions-*").strip()
    time_range = data.get("time_range", "24h").strip()

    result = execute_dql_query(
        dql_query=dql_query,
        target_field=target_field,
        index_pattern=index_pattern,
        time_range=time_range,
    )

    return jsonify(result), 200


# ── POST /api/dashboards/query/validate ─────────────────────────────────────

@dashboards_bp.route("/query/validate", methods=["POST"])
@role_required(25)
def handle_validate_query():
    """Validate DQL syntax without executing the query."""
    data = request.get_json(silent=True) or {}
    dql_query = data.get("dql_query", "").strip()

    is_valid, error_msg = validate_dql(dql_query)

    return jsonify({
        "is_valid": is_valid,
        "error": error_msg,
        "query": dql_query,
    }), 200


# ── POST /api/dashboards/query/explain ──────────────────────────────────────

@dashboards_bp.route("/query/explain", methods=["POST"])
@role_required(25)
def handle_explain_query():
    """Parse DQL and return the Query DSL and human-readable AST explanation."""
    data = request.get_json(silent=True) or {}
    dql_query = data.get("dql_query", "").strip()

    explanation = explain_dql(dql_query)

    return jsonify(explanation), 200


# ── POST /api/dashboards/query/save ─────────────────────────────────────────

@dashboards_bp.route("/query/save", methods=["POST"])
@role_required(50)
def handle_save_query_as_dashboard():
    """Save an ad-hoc DQL query as a new dashboard widget."""
    data = request.get_json(silent=True) or {}

    title = data.get("title", "").strip()
    dql_query = data.get("dql_query", "").strip()
    chart_type = data.get("chart_type", "bar").strip()
    target_field = data.get("target_field", "source.ip").strip()
    description = data.get("description", "").strip()
    index_pattern = data.get("index_pattern", "arkime-sessions-*").strip()
    time_range = data.get("time_range", "24h").strip()
    is_visible = data.get("is_visible", True)

    errors = []
    if not title:
        errors.append("title is required")
    if not dql_query:
        errors.append("dql_query is required")

    # Validate DQL syntax
    if dql_query:
        is_valid, syntax_err = validate_dql(dql_query)
        if not is_valid:
            errors.append(f"Invalid DQL syntax: {syntax_err}")

    if errors:
        return jsonify({"error": "Validation failed", "details": errors}), 400

    user = getattr(g, "current_user", {})
    widget = create_dashboard_widget(
        title=title,
        dql_query=dql_query,
        chart_type=chart_type,
        target_field=target_field,
        created_by=user.get("id"),
        description=description,
        index_pattern=index_pattern,
        time_range=time_range,
        is_visible=is_visible,
    )

    log_activity(
        action="SAVE_QUERY_AS_DASHBOARD",
        user_id=user.get("id"),
        user_email=user.get("email"),
        detail=f"Saved ad-hoc DQL query as widget '{title}'",
    )

    return jsonify({"message": "Query saved as dashboard widget", "dashboard": widget}), 201


# ── GET /api/dashboards/indices ─────────────────────────────────────────────

@dashboards_bp.route("/indices", methods=["GET"])
@role_required(25)
def handle_list_indices():
    """List available OpenSearch indices / datastreams."""
    indices = get_opensearch_indices()
    return jsonify({"indices": indices, "count": len(indices)}), 200
