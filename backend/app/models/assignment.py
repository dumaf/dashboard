"""Assignment & Submission CRUD — parameterized SQLite with Unix epoch timestamps."""

import uuid

from app.database import get_db
from app.utils.datetime_utils import current_epoch_timestamp, epoch_to_iso


def _format_assignment(row) -> dict | None:
    if row is None:
        return None
    d = dict(row)
    for key in ("created_at", "updated_at"):
        if key in d:
            d[f"{key}_epoch"] = d[key]
            d[key] = epoch_to_iso(d[key])
    if "due_date" in d and d["due_date"]:
        d["due_date_epoch"] = d["due_date"]
        d["due_date"] = epoch_to_iso(d["due_date"])
    return d


def _format_submission(row) -> dict | None:
    if row is None:
        return None
    d = dict(row)
    if "submitted_at" in d:
        d["submitted_at_epoch"] = d["submitted_at"]
        d["submitted_at"] = epoch_to_iso(d["submitted_at"])
    if "graded_at" in d and d["graded_at"]:
        d["graded_at_epoch"] = d["graded_at"]
        d["graded_at"] = epoch_to_iso(d["graded_at"])
    return d


# ── Assignment CRUD ──────────────────────────────────────────────────────────

def create_assignment(
    course_id: str,
    title: str,
    created_by: str,
    description: str = "",
    due_date: int | None = None,
    max_score: int = 100,
) -> dict:
    """Create a new assignment for a course."""
    assignment_id = str(uuid.uuid4())
    now = current_epoch_timestamp()

    with get_db() as conn:
        conn.execute(
            "INSERT INTO assignments "
            "(id, course_id, title, description, due_date, max_score, created_by, created_at, updated_at) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
            (assignment_id, course_id, title, description, due_date, max_score, created_by, now, now),
        )

    return get_assignment_by_id(assignment_id)


def get_assignment_by_id(assignment_id: str) -> dict | None:
    """Fetch a single assignment."""
    with get_db() as conn:
        cursor = conn.execute("SELECT * FROM assignments WHERE id = ?", (assignment_id,))
        return _format_assignment(cursor.fetchone())


def list_assignments_for_course(course_id: str) -> list[dict]:
    """List all assignments for a given course."""
    with get_db() as conn:
        cursor = conn.execute(
            "SELECT * FROM assignments WHERE course_id = ? ORDER BY created_at DESC",
            (course_id,),
        )
        return [_format_assignment(r) for r in cursor.fetchall()]


def update_assignment(assignment_id: str, **fields) -> dict | None:
    """Update allowed fields of an assignment."""
    allowed = {"title", "description", "due_date", "max_score"}
    to_update = {k: v for k, v in fields.items() if k in allowed}

    if not to_update:
        return get_assignment_by_id(assignment_id)

    to_update["updated_at"] = current_epoch_timestamp()

    set_clause = ", ".join(f"{k} = ?" for k in to_update)
    values = list(to_update.values()) + [assignment_id]

    with get_db() as conn:
        conn.execute(
            f"UPDATE assignments SET {set_clause} WHERE id = ?", values
        )

    return get_assignment_by_id(assignment_id)


def delete_assignment(assignment_id: str) -> bool:
    """Delete an assignment and its submissions."""
    with get_db() as conn:
        cursor = conn.execute("DELETE FROM assignments WHERE id = ?", (assignment_id,))
        return cursor.rowcount > 0


# ── Submission CRUD ──────────────────────────────────────────────────────────

def submit_assignment(
    assignment_id: str,
    user_id: str,
    text_content: str | None = None,
    file_path: str | None = None,
) -> dict:
    """Student submits an assignment. Raises ValueError if already submitted."""
    submission_id = str(uuid.uuid4())
    now = current_epoch_timestamp()

    with get_db() as conn:
        try:
            conn.execute(
                "INSERT INTO submissions "
                "(id, assignment_id, user_id, text_content, file_path, status, submitted_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?)",
                (submission_id, assignment_id, user_id, text_content, file_path, "submitted", now),
            )
        except Exception as e:
            if "UNIQUE constraint" in str(e):
                raise ValueError("You have already submitted this assignment")
            raise

    return get_submission_by_id(submission_id)


def get_submission_by_id(submission_id: str) -> dict | None:
    """Fetch a single submission."""
    with get_db() as conn:
        cursor = conn.execute("SELECT * FROM submissions WHERE id = ?", (submission_id,))
        return _format_submission(cursor.fetchone())


def grade_submission(
    submission_id: str,
    score: int,
    feedback: str | None = None,
) -> dict | None:
    """Teacher grades a submission."""
    now = current_epoch_timestamp()

    with get_db() as conn:
        conn.execute(
            "UPDATE submissions SET score = ?, feedback = ?, status = ?, graded_at = ? WHERE id = ?",
            (score, feedback, "graded", now, submission_id),
        )

    return get_submission_by_id(submission_id)


def get_submissions_for_user(user_id: str, status: str | None = None) -> list[dict]:
    """Get all submissions for a student, optionally filtered by status."""
    conditions = ["s.user_id = ?"]
    params = [user_id]

    if status:
        conditions.append("s.status = ?")
        params.append(status)

    where = f"WHERE {' AND '.join(conditions)}"

    query = f"""
    SELECT
        s.id, s.assignment_id, s.user_id, s.text_content, s.file_path,
        s.status, s.score, s.feedback, s.submitted_at, s.graded_at,
        a.title as assignment_title, a.course_id, a.due_date, a.max_score,
        c.title as course_title, c.code as course_code
    FROM submissions s
    JOIN assignments a ON s.assignment_id = a.id
    JOIN courses c ON a.course_id = c.id
    {where}
    ORDER BY s.submitted_at DESC
    """

    with get_db() as conn:
        cursor = conn.execute(query, params)
        results = []
        for row in cursor.fetchall():
            d = dict(row)
            submission = _format_submission({
                "id": d["id"],
                "assignment_id": d["assignment_id"],
                "user_id": d["user_id"],
                "text_content": d["text_content"],
                "file_path": d["file_path"],
                "status": d["status"],
                "score": d["score"],
                "feedback": d["feedback"],
                "submitted_at": d["submitted_at"],
                "graded_at": d["graded_at"],
            })
            submission["assignment_title"] = d["assignment_title"]
            submission["course_id"] = d["course_id"]
            submission["course_title"] = d["course_title"]
            submission["course_code"] = d["course_code"]
            submission["due_date"] = epoch_to_iso(d["due_date"]) if d["due_date"] else None
            submission["max_score"] = d["max_score"]
            results.append(submission)
        return results


def get_pending_submissions_for_teacher(teacher_id: str) -> list[dict]:
    """Get all ungraded submissions for courses created by this teacher."""
    query = """
    SELECT
        s.id, s.assignment_id, s.user_id, s.text_content, s.file_path,
        s.status, s.score, s.feedback, s.submitted_at, s.graded_at,
        a.title as assignment_title, a.course_id, a.max_score,
        c.title as course_title, c.code as course_code,
        u.full_name as student_name, u.email as student_email
    FROM submissions s
    JOIN assignments a ON s.assignment_id = a.id
    JOIN courses c ON a.course_id = c.id
    JOIN users u ON s.user_id = u.id
    WHERE s.status = 'submitted' AND c.created_by = ?
    ORDER BY s.submitted_at ASC
    """

    with get_db() as conn:
        cursor = conn.execute(query, (teacher_id,))
        results = []
        for row in cursor.fetchall():
            d = dict(row)
            submission = _format_submission({
                "id": d["id"],
                "assignment_id": d["assignment_id"],
                "user_id": d["user_id"],
                "text_content": d["text_content"],
                "file_path": d["file_path"],
                "status": d["status"],
                "score": d["score"],
                "feedback": d["feedback"],
                "submitted_at": d["submitted_at"],
                "graded_at": d["graded_at"],
            })
            submission["assignment_title"] = d["assignment_title"]
            submission["course_id"] = d["course_id"]
            submission["course_title"] = d["course_title"]
            submission["course_code"] = d["course_code"]
            submission["max_score"] = d["max_score"]
            submission["student_name"] = d["student_name"]
            submission["student_email"] = d["student_email"]
            results.append(submission)
        return results


def get_user_assignments(user_id: str) -> list[dict]:
    """Get all assignments across enrolled courses for a student, with submission status."""
    query = """
    SELECT
        a.id, a.course_id, a.title, a.description, a.due_date, a.max_score,
        a.created_at, a.updated_at,
        c.title as course_title, c.code as course_code,
        s.id as submission_id, s.status as submission_status,
        s.score, s.feedback, s.submitted_at, s.graded_at
    FROM assignments a
    JOIN courses c ON a.course_id = c.id
    JOIN course_enrollments e ON e.course_id = a.course_id AND e.user_id = ?
    LEFT JOIN submissions s ON s.assignment_id = a.id AND s.user_id = ?
    ORDER BY a.due_date ASC
    """

    with get_db() as conn:
        cursor = conn.execute(query, (user_id, user_id))
        results = []
        for row in cursor.fetchall():
            d = dict(row)
            assignment = _format_assignment({
                "id": d["id"],
                "course_id": d["course_id"],
                "title": d["title"],
                "description": d["description"],
                "due_date": d["due_date"],
                "max_score": d["max_score"],
                "created_at": d["created_at"],
                "updated_at": d["updated_at"],
            })
            assignment["course_title"] = d["course_title"]
            assignment["course_code"] = d["course_code"]
            assignment["submission_id"] = d["submission_id"]
            assignment["submission_status"] = d["submission_status"] or "pending"
            assignment["score"] = d["score"]
            assignment["feedback"] = d["feedback"]
            if d["submitted_at"]:
                assignment["submitted_at"] = epoch_to_iso(d["submitted_at"])
            if d["graded_at"]:
                assignment["graded_at"] = epoch_to_iso(d["graded_at"])
            results.append(assignment)
        return results
