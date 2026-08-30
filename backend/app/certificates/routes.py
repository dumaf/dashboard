"""Certificate routes — template management, issuance, and student gallery."""

from flask import Blueprint, g, jsonify, request

from app.models.certificate import (
    delete_template_for_course,
    get_template_for_course,
    get_user_certificates,
    issue_certificate,
    upsert_certificate_template,
    verify_certificate,
)
from app.models.course import get_course_by_id
from app.rbac.decorators import role_required
from app.utils.activity_logger import log_activity

certificates_bp = Blueprint("certificates", __name__, url_prefix="/api/certificates")


# ── POST /api/certificates/template/<course_id> ─────────────────────────────

@certificates_bp.route("/template/<course_id>", methods=["POST"])
@role_required(40)  # Teacher & Admin
def handle_upsert_template(course_id):
    """Upload or update the certificate template for a course."""
    course = get_course_by_id(course_id)
    if not course:
        return jsonify({"error": "Course not found"}), 404

    data = request.get_json(silent=True) or {}
    file_path = data.get("file_path", "").strip()

    if not file_path:
        return jsonify({"error": "file_path is required"}), 400

    user = getattr(g, "current_user", {})
    template = upsert_certificate_template(
        course_id=course_id,
        file_path=file_path,
        created_by=user.get("id"),
    )

    log_activity(
        action="UPSERT_CERT_TEMPLATE",
        user_id=user.get("id"),
        user_email=user.get("email"),
        detail=f"Updated certificate template for course {course['code']}",
    )

    return jsonify({"message": "Certificate template saved", "template": template}), 200


# ── GET /api/certificates/template/<course_id> ──────────────────────────────

@certificates_bp.route("/template/<course_id>", methods=["GET"])
@role_required(40)
def handle_get_template(course_id):
    """Check if a course has a certificate template."""
    template = get_template_for_course(course_id)
    if not template:
        return jsonify({"has_template": False, "template": None}), 200
    return jsonify({"has_template": True, "template": template}), 200


# ── DELETE /api/certificates/template/<course_id> ────────────────────────────

@certificates_bp.route("/template/<course_id>", methods=["DELETE"])
@role_required(40)
def handle_delete_template(course_id):
    """Remove the certificate template for a course."""
    success = delete_template_for_course(course_id)
    if not success:
        return jsonify({"error": "No template found for this course"}), 404

    user = getattr(g, "current_user", {})
    log_activity(
        action="DELETE_CERT_TEMPLATE",
        user_id=user.get("id"),
        user_email=user.get("email"),
        detail=f"Removed certificate template for course {course_id}",
    )

    return jsonify({"message": "Certificate template removed"}), 200


# ── GET /api/certificates/my-certificates ────────────────────────────────────

@certificates_bp.route("/my-certificates", methods=["GET"])
@role_required(10)
def handle_my_certificates():
    """Get all certificates earned by the current student."""
    user = getattr(g, "current_user", {})
    certificates = get_user_certificates(user.get("id"))
    return jsonify({"certificates": certificates, "count": len(certificates)}), 200


# ── POST /api/certificates/issue ─────────────────────────────────────────────

@certificates_bp.route("/issue", methods=["POST"])
@role_required(40)  # Teacher & Admin
def handle_issue_certificate():
    """Manually issue a certificate to a student."""
    data = request.get_json(silent=True) or {}

    student_id = data.get("user_id", "").strip()
    course_id = data.get("course_id", "").strip()
    grade = data.get("grade")

    errors = []
    if not student_id:
        errors.append("user_id is required")
    if not course_id:
        errors.append("course_id is required")
    if errors:
        return jsonify({"error": "Validation failed", "details": errors}), 400

    # Verify the course has a certificate template
    template = get_template_for_course(course_id)
    if not template:
        return jsonify({"error": "This course has no certificate template. Upload one first."}), 400

    try:
        certificate = issue_certificate(
            user_id=student_id,
            course_id=course_id,
            grade=grade,
        )
    except ValueError as e:
        return jsonify({"error": str(e)}), 409

    user = getattr(g, "current_user", {})
    log_activity(
        action="ISSUE_CERTIFICATE",
        user_id=user.get("id"),
        user_email=user.get("email"),
        detail=f"Issued certificate {certificate['certificate_id']} to {student_id}",
    )

    return jsonify({"message": "Certificate issued", "certificate": certificate}), 201


# ── GET /api/certificates/verify/<certificate_id> ────────────────────────────

@certificates_bp.route("/verify/<certificate_id>", methods=["GET"])
def handle_verify_certificate(certificate_id):
    """Public endpoint to verify a certificate by its CERT-XXXXXX-YYYYYY ID."""
    certificate = verify_certificate(certificate_id)
    if not certificate:
        return jsonify({"valid": False, "error": "Certificate not found"}), 404
    return jsonify({"valid": True, "certificate": certificate}), 200
