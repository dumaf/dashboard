"""Assignment routes — create, list, submit, and grade assignments."""

from flask import Blueprint, g, jsonify, request

from app.models.assignment import (
    create_assignment,
    delete_assignment,
    get_assignment_by_id,
    get_pending_submissions_for_teacher,
    get_submission_by_id,
    get_user_assignments,
    grade_submission,
    list_assignments_for_course,
    submit_assignment,
    update_assignment,
)
from app.models.course import get_course_by_id
from app.rbac.decorators import role_required
from app.utils.activity_logger import log_activity

assignments_bp = Blueprint("assignments", __name__, url_prefix="/api/assignments")


# ── POST /api/assignments ────────────────────────────────────────────────────

@assignments_bp.route("", methods=["POST"])
@role_required(40)  # Teacher & Admin
def handle_create_assignment():
    """Create a new assignment for a course."""
    data = request.get_json(silent=True) or {}

    course_id = data.get("course_id", "").strip()
    title = data.get("title", "").strip()
    description = data.get("description", "").strip()
    due_date = data.get("due_date")
    max_score = data.get("max_score", 100)

    errors = []
    if not course_id:
        errors.append("course_id is required")
    if not title:
        errors.append("title is required")
    if errors:
        return jsonify({"error": "Validation failed", "details": errors}), 400

    course = get_course_by_id(course_id)
    if not course:
        return jsonify({"error": "Course not found"}), 404

    user = getattr(g, "current_user", {})
    assignment = create_assignment(
        course_id=course_id,
        title=title,
        created_by=user.get("id"),
        description=description,
        due_date=due_date,
        max_score=max_score,
    )

    log_activity(
        action="CREATE_ASSIGNMENT",
        user_id=user.get("id"),
        user_email=user.get("email"),
        detail=f"Created assignment '{title}' for course {course['code']}",
    )

    return jsonify({"message": "Assignment created", "assignment": assignment}), 201


# ── GET /api/assignments/course/<course_id> ──────────────────────────────────

@assignments_bp.route("/course/<course_id>", methods=["GET"])
@role_required(10)
def handle_list_course_assignments(course_id):
    """List all assignments for a course."""
    course = get_course_by_id(course_id)
    if not course:
        return jsonify({"error": "Course not found"}), 404

    assignments = list_assignments_for_course(course_id)
    return jsonify({"assignments": assignments, "count": len(assignments)}), 200


# ── GET /api/assignments/my-assignments ──────────────────────────────────────

@assignments_bp.route("/my-assignments", methods=["GET"])
@role_required(10)
def handle_my_assignments():
    """Get all assignments for the current student across enrolled courses."""
    user = getattr(g, "current_user", {})
    user_id = user.get("id")

    assignments = get_user_assignments(user_id)

    pending = [a for a in assignments if a["submission_status"] == "pending"]
    submitted = [a for a in assignments if a["submission_status"] == "submitted"]
    graded = [a for a in assignments if a["submission_status"] == "graded"]

    return jsonify({
        "assignments": assignments,
        "pending": pending,
        "submitted": submitted,
        "graded": graded,
        "total": len(assignments),
    }), 200


# ── POST /api/assignments/<id>/submit ────────────────────────────────────────

@assignments_bp.route("/<assignment_id>/submit", methods=["POST"])
@role_required(10)
def handle_submit(assignment_id):
    """Student submits an assignment."""
    assignment = get_assignment_by_id(assignment_id)
    if not assignment:
        return jsonify({"error": "Assignment not found"}), 404

    data = request.get_json(silent=True) or {}
    text_content = data.get("text_content")
    file_path = data.get("file_path")

    if not text_content and not file_path:
        return jsonify({"error": "Either text_content or file_path is required"}), 400

    user = getattr(g, "current_user", {})

    try:
        submission = submit_assignment(
            assignment_id=assignment_id,
            user_id=user.get("id"),
            text_content=text_content,
            file_path=file_path,
        )
    except ValueError as e:
        return jsonify({"error": str(e)}), 409

    log_activity(
        action="SUBMIT_ASSIGNMENT",
        user_id=user.get("id"),
        user_email=user.get("email"),
        detail=f"Submitted assignment '{assignment['title']}'",
    )

    return jsonify({"message": "Assignment submitted", "submission": submission}), 201


# ── POST /api/assignments/<id>/grade ─────────────────────────────────────────

@assignments_bp.route("/<submission_id>/grade", methods=["POST"])
@role_required(40)  # Teacher & Admin
def handle_grade(submission_id):
    """Teacher grades a student submission."""
    submission = get_submission_by_id(submission_id)
    if not submission:
        return jsonify({"error": "Submission not found"}), 404

    data = request.get_json(silent=True) or {}
    score = data.get("score")
    feedback = data.get("feedback", "")

    if score is None:
        return jsonify({"error": "score is required"}), 400

    graded = grade_submission(
        submission_id=submission_id,
        score=int(score),
        feedback=feedback,
    )

    user = getattr(g, "current_user", {})
    log_activity(
        action="GRADE_SUBMISSION",
        user_id=user.get("id"),
        user_email=user.get("email"),
        detail=f"Graded submission {submission_id} with score {score}",
    )

    return jsonify({"message": "Submission graded", "submission": graded}), 200


# ── GET /api/assignments/pending-review ──────────────────────────────────────

@assignments_bp.route("/pending-review", methods=["GET"])
@role_required(40)
def handle_pending_review():
    """Get all ungraded submissions for this teacher's courses."""
    user = getattr(g, "current_user", {})
    submissions = get_pending_submissions_for_teacher(user.get("id"))
    return jsonify({"submissions": submissions, "count": len(submissions)}), 200


# ── PUT /api/assignments/<id> ────────────────────────────────────────────────

@assignments_bp.route("/<assignment_id>", methods=["PUT"])
@role_required(40)
def handle_update_assignment(assignment_id):
    """Update an assignment."""
    assignment = get_assignment_by_id(assignment_id)
    if not assignment:
        return jsonify({"error": "Assignment not found"}), 404

    data = request.get_json(silent=True) or {}
    updated = update_assignment(assignment_id, **data)

    user = getattr(g, "current_user", {})
    log_activity(
        action="UPDATE_ASSIGNMENT",
        user_id=user.get("id"),
        user_email=user.get("email"),
        detail=f"Updated assignment {assignment_id}",
    )

    return jsonify({"message": "Assignment updated", "assignment": updated}), 200


# ── DELETE /api/assignments/<id> ─────────────────────────────────────────────

@assignments_bp.route("/<assignment_id>", methods=["DELETE"])
@role_required(40)
def handle_delete_assignment(assignment_id):
    """Delete an assignment."""
    assignment = get_assignment_by_id(assignment_id)
    if not assignment:
        return jsonify({"error": "Assignment not found"}), 404

    success = delete_assignment(assignment_id)
    if not success:
        return jsonify({"error": "Failed to delete assignment"}), 500

    user = getattr(g, "current_user", {})
    log_activity(
        action="DELETE_ASSIGNMENT",
        user_id=user.get("id"),
        user_email=user.get("email"),
        detail=f"Deleted assignment '{assignment['title']}'",
    )

    return jsonify({"message": "Assignment deleted"}), 200
