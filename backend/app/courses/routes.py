"""Course routes — API endpoints for managing courses and student enrollments."""

from flask import Blueprint, g, jsonify, request

from app.models.course import (
    create_course,
    delete_course,
    enroll_user,
    get_course_by_id,
    get_user_enrollments,
    list_courses,
    set_course_published,
    unenroll_user,
    update_course,
)
from app.rbac.decorators import role_required
from app.utils.activity_logger import log_activity

courses_bp = Blueprint("courses", __name__, url_prefix="/api/courses")


# ── POST /api/courses ────────────────────────────────────────────────────────

@courses_bp.route("", methods=["POST"])
@role_required(40)  # Teacher (40), Admin (50), Superadmin (100)
def handle_create_course():
    """Create a new course."""
    data = request.get_json(silent=True) or {}

    title = data.get("title", "").strip()
    code = data.get("code", "").strip()
    description = data.get("description", "").strip()
    category = data.get("category", "").strip()
    difficulty = data.get("difficulty", "").strip()
    duration = data.get("duration", "").strip()
    thumbnail = data.get("thumbnail", "").strip()
    tags = data.get("tags", [])
    is_published = bool(data.get("is_published", False))

    errors = []
    if not title:
        errors.append("title is required")
    if not code:
        errors.append("code is required")

    if errors:
        return jsonify({"error": "Validation failed", "details": errors}), 400

    creator = getattr(g, "current_user", {})
    creator_id = creator.get("id")

    try:
        course = create_course(
            title=title,
            code=code,
            created_by=creator_id,
            description=description,
            category=category,
            difficulty=difficulty,
            duration=duration,
            thumbnail=thumbnail,
            tags=tags,
            is_published=is_published,
        )
    except ValueError as e:
        return jsonify({"error": str(e)}), 409

    log_activity(
        action="CREATE_COURSE",
        user_id=creator_id,
        user_email=creator.get("email"),
        detail=f"Created course '{code}' ({title})",
    )

    return jsonify({"message": "Course created successfully", "course": course}), 201


# ── GET /api/courses ─────────────────────────────────────────────────────────

@courses_bp.route("", methods=["GET"])
@role_required(10)
def handle_list_courses():
    """Browse and search courses."""
    category = request.args.get("category")
    difficulty = request.args.get("difficulty")
    search_query = request.args.get("q") or request.args.get("search")
    show_all = request.args.get("all", "false").lower() == "true"

    user = getattr(g, "current_user", {})
    user_role_level = user.get("role_level", 0)

    # Students (role_level < 40) can only view published courses
    if user_role_level < 40 or not show_all:
        is_published_only = True
    else:
        is_published_only = False

    courses = list_courses(
        category=category,
        difficulty=difficulty,
        search_query=search_query,
        is_published_only=is_published_only,
    )

    return jsonify({"courses": courses, "count": len(courses)}), 200


# ── GET /api/courses/my-courses ──────────────────────────────────────────────

@courses_bp.route("/my-courses", methods=["GET"])
@role_required(10)
def handle_my_courses():
    """Get ongoing and completed courses for current authenticated student."""
    status_filter = request.args.get("status")
    user = getattr(g, "current_user", {})
    user_id = user.get("id")

    enrollments = get_user_enrollments(user_id=user_id, status=status_filter)
    
    ongoing = [e for e in enrollments if e["status"] == "ongoing"]
    completed = [e for e in enrollments if e["status"] == "completed"]

    return jsonify({
        "enrollments": enrollments,
        "ongoing": ongoing,
        "completed": completed,
        "total": len(enrollments),
    }), 200


# ── GET /api/courses/<id> ────────────────────────────────────────────────────

@courses_bp.route("/<course_id>", methods=["GET"])
@role_required(10)
def handle_get_course(course_id):
    """Fetch details of a single course."""
    course = get_course_by_id(course_id)
    if not course:
        return jsonify({"error": "Course not found"}), 404

    user = getattr(g, "current_user", {})
    if user.get("role_level", 0) < 40 and not course["is_published"]:
        return jsonify({"error": "Course not published"}), 403

    return jsonify({"course": course}), 200


# ── PUT /api/courses/<id> ────────────────────────────────────────────────────

@courses_bp.route("/<course_id>", methods=["PUT"])
@role_required(40)  # Teacher & Admin
def handle_update_course(course_id):
    """Update course details."""
    course = get_course_by_id(course_id)
    if not course:
        return jsonify({"error": "Course not found"}), 404

    data = request.get_json(silent=True) or {}

    try:
        updated = update_course(course_id, **data)
    except ValueError as e:
        return jsonify({"error": str(e)}), 409

    user = getattr(g, "current_user", {})
    log_activity(
        action="UPDATE_COURSE",
        user_id=user.get("id"),
        user_email=user.get("email"),
        detail=f"Updated course {course_id}",
    )

    return jsonify({"message": "Course updated successfully", "course": updated}), 200


# ── PATCH /api/courses/<id>/publish ──────────────────────────────────────────

@courses_bp.route("/<course_id>/publish", methods=["PATCH"])
@role_required(40)  # Teacher & Admin
def handle_publish_course(course_id):
    """Publish or unpublish a course."""
    course = get_course_by_id(course_id)
    if not course:
        return jsonify({"error": "Course not found"}), 404

    data = request.get_json(silent=True) or {}
    is_published = bool(data.get("is_published", True))

    updated = set_course_published(course_id, is_published)

    user = getattr(g, "current_user", {})
    action = "PUBLISH_COURSE" if is_published else "UNPUBLISH_COURSE"
    log_activity(
        action=action,
        user_id=user.get("id"),
        user_email=user.get("email"),
        detail=f"{action} for course {course_id}",
    )

    return jsonify({
        "message": f"Course {'published' if is_published else 'unpublished'} successfully",
        "course": updated,
    }), 200


# ── DELETE /api/courses/<id> ─────────────────────────────────────────────────

@courses_bp.route("/<course_id>", methods=["DELETE"])
@role_required(40)  # Teacher & Admin
def handle_delete_course(course_id):
    """Delete a course."""
    course = get_course_by_id(course_id)
    if not course:
        return jsonify({"error": "Course not found"}), 404

    success = delete_course(course_id)
    if not success:
        return jsonify({"error": "Failed to delete course"}), 500

    user = getattr(g, "current_user", {})
    log_activity(
        action="DELETE_COURSE",
        user_id=user.get("id"),
        user_email=user.get("email"),
        detail=f"Deleted course '{course['code']}'",
    )

    return jsonify({"message": "Course deleted successfully"}), 200


# ── POST /api/courses/<id>/enroll ────────────────────────────────────────────

@courses_bp.route("/<course_id>/enroll", methods=["POST"])
@role_required(10)  # Student / User
def handle_enroll(course_id):
    """Enroll current student in a published course."""
    course = get_course_by_id(course_id)
    if not course:
        return jsonify({"error": "Course not found"}), 404

    user = getattr(g, "current_user", {})
    user_id = user.get("id")

    if user.get("role_level", 0) < 40 and not course["is_published"]:
        return jsonify({"error": "Cannot enroll in an unpublished course"}), 403

    try:
        enrollment = enroll_user(user_id=user_id, course_id=course_id)
    except ValueError as e:
        return jsonify({"error": str(e)}), 409

    log_activity(
        action="ENROLL_COURSE",
        user_id=user_id,
        user_email=user.get("email"),
        detail=f"Enrolled in course '{course['code']}'",
    )

    return jsonify({
        "message": "Enrolled successfully",
        "enrollment": enrollment,
    }), 201


# ── POST /api/courses/<id>/unenroll ──────────────────────────────────────────

@courses_bp.route("/<course_id>/unenroll", methods=["POST"])
@role_required(10)
def handle_unenroll(course_id):
    """Unenroll current student from a course."""
    user = getattr(g, "current_user", {})
    user_id = user.get("id")

    success = unenroll_user(user_id=user_id, course_id=course_id)
    if not success:
        return jsonify({"error": "Enrollment record not found"}), 404

    log_activity(
        action="UNENROLL_COURSE",
        user_id=user_id,
        user_email=user.get("email"),
        detail=f"Unenrolled from course {course_id}",
    )

    return jsonify({"message": "Unenrolled successfully"}), 200
