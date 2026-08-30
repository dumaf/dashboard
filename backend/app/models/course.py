"""Course model & CRUD operations — parameterized SQLite queries with Unix epoch timestamps."""

import json
import uuid

from app.database import get_db
from app.utils.datetime_utils import current_epoch_timestamp, epoch_to_iso


def _format_course_dict(row) -> dict | None:
    if row is None:
        return None
    d = dict(row)
    if "created_at" in d:
        d["created_at_epoch"] = d["created_at"]
        d["created_at"] = epoch_to_iso(d["created_at"])
    if "updated_at" in d:
        d["updated_at_epoch"] = d["updated_at"]
        d["updated_at"] = epoch_to_iso(d["updated_at"])
    if "is_published" in d:
        d["is_published"] = bool(d["is_published"])
    if "tags" in d and d["tags"]:
        try:
            d["tags"] = json.loads(d["tags"])
        except (json.JSONDecodeError, TypeError):
            if isinstance(d["tags"], str):
                d["tags"] = [t.strip() for t in d["tags"].split(",") if t.strip()]
    return d


def _format_enrollment_dict(row) -> dict | None:
    if row is None:
        return None
    d = dict(row)
    if "enrolled_at" in d:
        d["enrolled_at_epoch"] = d["enrolled_at"]
        d["enrolled_at"] = epoch_to_iso(d["enrolled_at"])
    if "updated_at" in d:
        d["updated_at_epoch"] = d["updated_at"]
        d["updated_at"] = epoch_to_iso(d["updated_at"])
    return d


# ── Course CRUD ──────────────────────────────────────────────────────────────

def create_course(
    title: str,
    code: str,
    created_by: str,
    description: str = "",
    category: str = "",
    difficulty: str = "",
    duration: str = "",
    thumbnail: str = "",
    tags: list[str] | str | None = None,
    is_published: bool = False,
) -> dict:
    """Create a new course. Raises ValueError if code already exists."""
    course_id = str(uuid.uuid4())
    now = current_epoch_timestamp()

    if isinstance(tags, list):
        tags_str = json.dumps(tags)
    elif isinstance(tags, str):
        tags_str = tags
    else:
        tags_str = "[]"

    pub_val = 1 if is_published else 0

    with get_db() as conn:
        try:
            conn.execute(
                "INSERT INTO courses "
                "(id, title, code, description, category, difficulty, duration, thumbnail, tags, is_published, created_by, created_at, updated_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (
                    course_id,
                    title,
                    code,
                    description,
                    category,
                    difficulty,
                    duration,
                    thumbnail,
                    tags_str,
                    pub_val,
                    created_by,
                    now,
                    now,
                ),
            )
        except Exception as e:
            if "UNIQUE constraint" in str(e):
                raise ValueError(f"Course code already exists: {code}")
            raise

    return get_course_by_id(course_id)


def get_course_by_id(course_id: str) -> dict | None:
    """Fetch a course by ID."""
    with get_db() as conn:
        cursor = conn.execute("SELECT * FROM courses WHERE id = ?", (course_id,))
        return _format_course_dict(cursor.fetchone())


def get_course_by_code(code: str) -> dict | None:
    """Fetch a course by unique code."""
    with get_db() as conn:
        cursor = conn.execute("SELECT * FROM courses WHERE code = ?", (code,))
        return _format_course_dict(cursor.fetchone())


def list_courses(
    category: str | None = None,
    difficulty: str | None = None,
    search_query: str | None = None,
    is_published_only: bool = False,
) -> list[dict]:
    """List and filter courses."""
    conditions = []
    params = []

    if is_published_only:
        conditions.append("is_published = 1")

    if category:
        conditions.append("category = ?")
        params.append(category)

    if difficulty:
        conditions.append("difficulty = ?")
        params.append(difficulty)

    if search_query:
        like_pat = f"%{search_query}%"
        conditions.append("(title LIKE ? OR code LIKE ? OR tags LIKE ?)")
        params.extend([like_pat, like_pat, like_pat])

    where = f"WHERE {' AND '.join(conditions)}" if conditions else ""

    with get_db() as conn:
        cursor = conn.execute(
            f"SELECT * FROM courses {where} ORDER BY created_at DESC", params
        )
        return [_format_course_dict(r) for r in cursor.fetchall()]


def update_course(course_id: str, **fields) -> dict | None:
    """Update allowed fields of a course."""
    allowed = {
        "title",
        "code",
        "description",
        "category",
        "difficulty",
        "duration",
        "thumbnail",
        "tags",
        "is_published",
    }
    to_update = {k: v for k, v in fields.items() if k in allowed}

    if not to_update:
        return get_course_by_id(course_id)

    if "tags" in to_update and isinstance(to_update["tags"], list):
        to_update["tags"] = json.dumps(to_update["tags"])

    if "is_published" in to_update:
        to_update["is_published"] = 1 if to_update["is_published"] else 0

    to_update["updated_at"] = current_epoch_timestamp()

    set_clause = ", ".join(f"{k} = ?" for k in to_update)
    values = list(to_update.values()) + [course_id]

    with get_db() as conn:
        try:
            conn.execute(
                f"UPDATE courses SET {set_clause} WHERE id = ?", values
            )
        except Exception as e:
            if "UNIQUE constraint" in str(e):
                raise ValueError("Course code already exists")
            raise

    return get_course_by_id(course_id)


def set_course_published(course_id: str, is_published: bool) -> dict | None:
    """Publish or unpublish a course."""
    return update_course(course_id, is_published=is_published)


def delete_course(course_id: str) -> bool:
    """Delete a course and its enrollments."""
    with get_db() as conn:
        cursor = conn.execute("DELETE FROM courses WHERE id = ?", (course_id,))
        return cursor.rowcount > 0


# ── Enrollment Operations ────────────────────────────────────────────────────

def enroll_user(user_id: str, course_id: str) -> dict:
    """Enroll a user into a course. Raises ValueError if already enrolled or course not found."""
    course = get_course_by_id(course_id)
    if not course:
        raise ValueError("Course not found")

    now = current_epoch_timestamp()
    with get_db() as conn:
        try:
            conn.execute(
                "INSERT INTO course_enrollments (user_id, course_id, status, progress, enrolled_at, updated_at) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (user_id, course_id, "ongoing", 0.0, now, now),
            )
        except Exception as e:
            if "UNIQUE constraint" in str(e):
                raise ValueError("User is already enrolled in this course")
            raise

    return {
        "user_id": user_id,
        "course_id": course_id,
        "status": "ongoing",
        "progress": 0.0,
        "enrolled_at": epoch_to_iso(now),
        "enrolled_at_epoch": now,
        "course": course,
    }


def unenroll_user(user_id: str, course_id: str) -> bool:
    """Unenroll a user from a course."""
    with get_db() as conn:
        cursor = conn.execute(
            "DELETE FROM course_enrollments WHERE user_id = ? AND course_id = ?",
            (user_id, course_id),
        )
        return cursor.rowcount > 0


def get_user_enrollments(user_id: str, status: str | None = None) -> list[dict]:
    """Get all enrolled courses for a user, optionally filtered by status ('ongoing' or 'completed')."""
    conditions = ["e.user_id = ?"]
    params = [user_id]

    if status:
        conditions.append("e.status = ?")
        params.append(status)

    where = f"WHERE {' AND '.join(conditions)}"

    query = f"""
    SELECT 
        e.id as enrollment_id, e.user_id, e.course_id, e.status as enrollment_status, 
        e.progress, e.enrolled_at, e.updated_at as enrollment_updated_at,
        c.title, c.code, c.description, c.category, c.difficulty, c.duration, 
        c.thumbnail, c.tags, c.is_published, c.created_by, c.created_at, c.updated_at
    FROM course_enrollments e
    JOIN courses c ON e.course_id = c.id
    {where}
    ORDER BY e.enrolled_at DESC
    """

    with get_db() as conn:
        cursor = conn.execute(query, params)
        results = []
        for row in cursor.fetchall():
            d = dict(row)
            enrollment_info = {
                "enrollment_id": d["enrollment_id"],
                "status": d["enrollment_status"],
                "progress": d["progress"],
                "enrolled_at": epoch_to_iso(d["enrolled_at"]),
                "enrolled_at_epoch": d["enrolled_at"],
            }
            course_info = _format_course_dict({
                "id": d["course_id"],
                "title": d["title"],
                "code": d["code"],
                "description": d["description"],
                "category": d["category"],
                "difficulty": d["difficulty"],
                "duration": d["duration"],
                "thumbnail": d["thumbnail"],
                "tags": d["tags"],
                "is_published": d["is_published"],
                "created_by": d["created_by"],
                "created_at": d["created_at"],
                "updated_at": d["updated_at"],
            })
            enrollment_info["course"] = course_info
            results.append(enrollment_info)
        return results
