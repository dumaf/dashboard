"""Certificate template & issued certificate CRUD — parameterized SQLite with Unix epoch timestamps."""

import hashlib
import uuid

from app.database import get_db
from app.utils.datetime_utils import current_epoch_timestamp, epoch_to_iso


def _format_template(row) -> dict | None:
    if row is None:
        return None
    d = dict(row)
    if "created_at" in d:
        d["created_at_epoch"] = d["created_at"]
        d["created_at"] = epoch_to_iso(d["created_at"])
    return d


def _format_certificate(row) -> dict | None:
    if row is None:
        return None
    d = dict(row)
    if "issued_at" in d:
        d["issued_at_epoch"] = d["issued_at"]
        d["issued_at"] = epoch_to_iso(d["issued_at"])
    return d


def _generate_certificate_id() -> str:
    """Generate a unique certificate ID like CERT-123456-ABCDEF."""
    now = current_epoch_timestamp()
    random_part = uuid.uuid4().hex[:6].upper()
    hash_part = hashlib.sha256(f"{now}{random_part}".encode()).hexdigest()[:6].upper()
    return f"CERT-{hash_part}-{random_part}"


# ── Certificate Template CRUD ────────────────────────────────────────────────

def upsert_certificate_template(
    course_id: str,
    file_path: str,
    created_by: str,
) -> dict:
    """Create or update the certificate template for a course."""
    now = current_epoch_timestamp()

    with get_db() as conn:
        existing = conn.execute(
            "SELECT id FROM certificate_templates WHERE course_id = ?",
            (course_id,),
        ).fetchone()

        if existing:
            conn.execute(
                "UPDATE certificate_templates SET file_path = ?, created_by = ?, created_at = ? WHERE course_id = ?",
                (file_path, created_by, now, course_id),
            )
        else:
            template_id = str(uuid.uuid4())
            conn.execute(
                "INSERT INTO certificate_templates (id, course_id, file_path, created_by, created_at) "
                "VALUES (?, ?, ?, ?, ?)",
                (template_id, course_id, file_path, created_by, now),
            )

    return get_template_for_course(course_id)


def get_template_for_course(course_id: str) -> dict | None:
    """Get the certificate template for a course, if one exists."""
    with get_db() as conn:
        cursor = conn.execute(
            "SELECT * FROM certificate_templates WHERE course_id = ?",
            (course_id,),
        )
        return _format_template(cursor.fetchone())


def delete_template_for_course(course_id: str) -> bool:
    """Remove the certificate template for a course."""
    with get_db() as conn:
        cursor = conn.execute(
            "DELETE FROM certificate_templates WHERE course_id = ?",
            (course_id,),
        )
        return cursor.rowcount > 0


# ── Issued Certificate CRUD ─────────────────────────────────────────────────

def issue_certificate(
    user_id: str,
    course_id: str,
    grade: str | None = None,
) -> dict:
    """Issue a certificate to a student. Raises ValueError if already issued."""
    cert_id = str(uuid.uuid4())
    certificate_id = _generate_certificate_id()
    now = current_epoch_timestamp()

    with get_db() as conn:
        try:
            conn.execute(
                "INSERT INTO certificates "
                "(id, user_id, course_id, certificate_id, grade, issued_at) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (cert_id, user_id, course_id, certificate_id, grade, now),
            )
        except Exception as e:
            if "UNIQUE constraint" in str(e):
                raise ValueError("Certificate already issued for this user and course")
            raise

    return get_certificate_by_id(cert_id)


def get_certificate_by_id(cert_id: str) -> dict | None:
    """Fetch a certificate by its internal ID."""
    query = """
    SELECT
        cert.id, cert.user_id, cert.course_id, cert.certificate_id,
        cert.grade, cert.issued_at,
        c.title as course_title, c.code as course_code,
        u.full_name as student_name, u.email as student_email
    FROM certificates cert
    JOIN courses c ON cert.course_id = c.id
    JOIN users u ON cert.user_id = u.id
    WHERE cert.id = ?
    """
    with get_db() as conn:
        cursor = conn.execute(query, (cert_id,))
        row = cursor.fetchone()
        if row is None:
            return None
        d = dict(row)
        result = _format_certificate({
            "id": d["id"],
            "user_id": d["user_id"],
            "course_id": d["course_id"],
            "certificate_id": d["certificate_id"],
            "grade": d["grade"],
            "issued_at": d["issued_at"],
        })
        result["course_title"] = d["course_title"]
        result["course_code"] = d["course_code"]
        result["student_name"] = d["student_name"]
        result["student_email"] = d["student_email"]
        return result


def get_user_certificates(user_id: str) -> list[dict]:
    """Get all certificates earned by a student."""
    query = """
    SELECT
        cert.id, cert.user_id, cert.course_id, cert.certificate_id,
        cert.grade, cert.issued_at,
        c.title as course_title, c.code as course_code
    FROM certificates cert
    JOIN courses c ON cert.course_id = c.id
    WHERE cert.user_id = ?
    ORDER BY cert.issued_at DESC
    """
    with get_db() as conn:
        cursor = conn.execute(query, (user_id,))
        results = []
        for row in cursor.fetchall():
            d = dict(row)
            cert = _format_certificate({
                "id": d["id"],
                "user_id": d["user_id"],
                "course_id": d["course_id"],
                "certificate_id": d["certificate_id"],
                "grade": d["grade"],
                "issued_at": d["issued_at"],
            })
            cert["course_title"] = d["course_title"]
            cert["course_code"] = d["course_code"]
            results.append(cert)
        return results


def verify_certificate(certificate_id: str) -> dict | None:
    """Verify a certificate by its public CERT-XXXXXX-YYYYYY ID."""
    query = """
    SELECT
        cert.id, cert.user_id, cert.course_id, cert.certificate_id,
        cert.grade, cert.issued_at,
        c.title as course_title, c.code as course_code,
        u.full_name as student_name
    FROM certificates cert
    JOIN courses c ON cert.course_id = c.id
    JOIN users u ON cert.user_id = u.id
    WHERE cert.certificate_id = ?
    """
    with get_db() as conn:
        cursor = conn.execute(query, (certificate_id,))
        row = cursor.fetchone()
        if row is None:
            return None
        d = dict(row)
        result = _format_certificate({
            "id": d["id"],
            "user_id": d["user_id"],
            "course_id": d["course_id"],
            "certificate_id": d["certificate_id"],
            "grade": d["grade"],
            "issued_at": d["issued_at"],
        })
        result["course_title"] = d["course_title"]
        result["course_code"] = d["course_code"]
        result["student_name"] = d["student_name"]
        return result
