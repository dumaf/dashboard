import os
import sqlite3
from contextlib import contextmanager

# Database file lives next to the backend/ directory at runtime
_DB_PATH = os.path.join(os.path.dirname(os.path.dirname(__file__)), "purple.db")

# ── Schema ───────────────────────────────────────────────────────────────────

_USERS_TABLE = """
CREATE TABLE IF NOT EXISTS users (
    id            TEXT PRIMARY KEY,
    email         TEXT UNIQUE NOT NULL,
    full_name     TEXT NOT NULL,
    role          TEXT NOT NULL,
    role_level    INTEGER NOT NULL,
    password_hash TEXT NOT NULL,
    is_active     INTEGER NOT NULL DEFAULT 1,
    created_at    INTEGER NOT NULL,
    updated_at    INTEGER NOT NULL
);
"""

_ACTIVITY_LOGS_TABLE = """
CREATE TABLE IF NOT EXISTS activity_logs (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id     TEXT,
    user_email  TEXT,
    action      TEXT NOT NULL,
    detail      TEXT,
    ip_address  TEXT,
    user_agent  TEXT,
    timestamp   INTEGER NOT NULL
);
"""

_COURSES_TABLE = """
CREATE TABLE IF NOT EXISTS courses (
    id           TEXT PRIMARY KEY,
    title        TEXT NOT NULL,
    code         TEXT UNIQUE NOT NULL,
    description  TEXT,
    category     TEXT,
    difficulty   TEXT,
    duration     TEXT,
    thumbnail    TEXT,
    tags         TEXT,
    is_published INTEGER NOT NULL DEFAULT 0,
    created_by   TEXT NOT NULL,
    created_at   INTEGER NOT NULL,
    updated_at   INTEGER NOT NULL,
    FOREIGN KEY (created_by) REFERENCES users(id)
);
"""

_COURSE_ENROLLMENTS_TABLE = """
CREATE TABLE IF NOT EXISTS course_enrollments (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id     TEXT NOT NULL,
    course_id   TEXT NOT NULL,
    status      TEXT NOT NULL DEFAULT 'ongoing',
    progress    REAL NOT NULL DEFAULT 0.0,
    enrolled_at INTEGER NOT NULL,
    updated_at  INTEGER NOT NULL,
    UNIQUE(user_id, course_id),
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE
);
"""

_COURSE_MODULES_TABLE = """
CREATE TABLE IF NOT EXISTS course_modules (
    id          TEXT PRIMARY KEY,
    course_id   TEXT NOT NULL,
    title       TEXT NOT NULL,
    sort_order  INTEGER NOT NULL DEFAULT 0,
    created_at  INTEGER NOT NULL,
    updated_at  INTEGER NOT NULL,
    FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE
);
"""

_COURSE_MATERIALS_TABLE = """
CREATE TABLE IF NOT EXISTS course_materials (
    id          TEXT PRIMARY KEY,
    module_id   TEXT NOT NULL,
    course_id   TEXT NOT NULL,
    title       TEXT NOT NULL,
    type        TEXT NOT NULL,
    url         TEXT,
    sort_order  INTEGER NOT NULL DEFAULT 0,
    created_at  INTEGER NOT NULL,
    FOREIGN KEY (module_id) REFERENCES course_modules(id) ON DELETE CASCADE,
    FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE
);
"""

_ASSIGNMENTS_TABLE = """
CREATE TABLE IF NOT EXISTS assignments (
    id          TEXT PRIMARY KEY,
    course_id   TEXT NOT NULL,
    title       TEXT NOT NULL,
    description TEXT,
    due_date    INTEGER,
    max_score   INTEGER NOT NULL DEFAULT 100,
    created_by  TEXT NOT NULL,
    created_at  INTEGER NOT NULL,
    updated_at  INTEGER NOT NULL,
    FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE,
    FOREIGN KEY (created_by) REFERENCES users(id)
);
"""

_SUBMISSIONS_TABLE = """
CREATE TABLE IF NOT EXISTS submissions (
    id              TEXT PRIMARY KEY,
    assignment_id   TEXT NOT NULL,
    user_id         TEXT NOT NULL,
    text_content    TEXT,
    file_path       TEXT,
    status          TEXT NOT NULL DEFAULT 'submitted',
    score           INTEGER,
    feedback        TEXT,
    submitted_at    INTEGER NOT NULL,
    graded_at       INTEGER,
    UNIQUE(assignment_id, user_id),
    FOREIGN KEY (assignment_id) REFERENCES assignments(id) ON DELETE CASCADE,
    FOREIGN KEY (user_id) REFERENCES users(id)
);
"""

_CERTIFICATE_TEMPLATES_TABLE = """
CREATE TABLE IF NOT EXISTS certificate_templates (
    id          TEXT PRIMARY KEY,
    course_id   TEXT UNIQUE NOT NULL,
    file_path   TEXT NOT NULL,
    created_by  TEXT NOT NULL,
    created_at  INTEGER NOT NULL,
    FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE,
    FOREIGN KEY (created_by) REFERENCES users(id)
);
"""

_CERTIFICATES_TABLE = """
CREATE TABLE IF NOT EXISTS certificates (
    id              TEXT PRIMARY KEY,
    user_id         TEXT NOT NULL,
    course_id       TEXT NOT NULL,
    certificate_id  TEXT UNIQUE NOT NULL,
    grade           TEXT,
    issued_at       INTEGER NOT NULL,
    UNIQUE(user_id, course_id),
    FOREIGN KEY (user_id) REFERENCES users(id),
    FOREIGN KEY (course_id) REFERENCES courses(id) ON DELETE CASCADE
);
"""

_CUSTOM_DASHBOARDS_TABLE = """
CREATE TABLE IF NOT EXISTS custom_dashboards (
    id              TEXT PRIMARY KEY,
    title           TEXT NOT NULL,
    description     TEXT,
    dql_query       TEXT NOT NULL,
    index_pattern   TEXT NOT NULL DEFAULT 'arkime-sessions-*',
    chart_type      TEXT NOT NULL,
    target_field    TEXT NOT NULL,
    time_range      TEXT NOT NULL DEFAULT '24h',
    is_visible      INTEGER NOT NULL DEFAULT 1,
    created_by      TEXT NOT NULL,
    created_at      INTEGER NOT NULL,
    updated_at      INTEGER NOT NULL,
    FOREIGN KEY (created_by) REFERENCES users(id)
);
"""

_CREATE_INDEX_EMAIL = (
    "CREATE INDEX IF NOT EXISTS idx_users_email ON users (email);"
)
_CREATE_INDEX_LOGS_USER = (
    "CREATE INDEX IF NOT EXISTS idx_logs_user_id ON activity_logs (user_id);"
)
_CREATE_INDEX_LOGS_ACTION = (
    "CREATE INDEX IF NOT EXISTS idx_logs_action ON activity_logs (action);"
)
_CREATE_INDEX_LOGS_TS = (
    "CREATE INDEX IF NOT EXISTS idx_logs_timestamp ON activity_logs (timestamp);"
)
_CREATE_INDEX_COURSES_CODE = (
    "CREATE INDEX IF NOT EXISTS idx_courses_code ON courses (code);"
)
_CREATE_INDEX_COURSES_CATEGORY = (
    "CREATE INDEX IF NOT EXISTS idx_courses_category ON courses (category);"
)
_CREATE_INDEX_ENROLLMENTS_USER = (
    "CREATE INDEX IF NOT EXISTS idx_enrollments_user_id ON course_enrollments (user_id);"
)
_CREATE_INDEX_MODULES_COURSE = (
    "CREATE INDEX IF NOT EXISTS idx_modules_course_id ON course_modules (course_id);"
)
_CREATE_INDEX_MATERIALS_MODULE = (
    "CREATE INDEX IF NOT EXISTS idx_materials_module_id ON course_materials (module_id);"
)
_CREATE_INDEX_ASSIGNMENTS_COURSE = (
    "CREATE INDEX IF NOT EXISTS idx_assignments_course_id ON assignments (course_id);"
)
_CREATE_INDEX_SUBMISSIONS_ASSIGNMENT = (
    "CREATE INDEX IF NOT EXISTS idx_submissions_assignment_id ON submissions (assignment_id);"
)
_CREATE_INDEX_SUBMISSIONS_USER = (
    "CREATE INDEX IF NOT EXISTS idx_submissions_user_id ON submissions (user_id);"
)
_CREATE_INDEX_CERTS_USER = (
    "CREATE INDEX IF NOT EXISTS idx_certificates_user_id ON certificates (user_id);"
)
_CREATE_INDEX_CERTS_COURSE = (
    "CREATE INDEX IF NOT EXISTS idx_certificates_course_id ON certificates (course_id);"
)
_CREATE_INDEX_DASHBOARDS_VISIBLE = (
    "CREATE INDEX IF NOT EXISTS idx_dashboards_visible ON custom_dashboards (is_visible);"
)


def init_db():
    """Create tables and indices if they don't exist."""
    conn = sqlite3.connect(_DB_PATH)
    try:
        cursor = conn.cursor()
        cursor.execute(_USERS_TABLE)
        cursor.execute(_ACTIVITY_LOGS_TABLE)
        cursor.execute(_COURSES_TABLE)
        cursor.execute(_COURSE_ENROLLMENTS_TABLE)
        cursor.execute(_COURSE_MODULES_TABLE)
        cursor.execute(_COURSE_MATERIALS_TABLE)
        cursor.execute(_ASSIGNMENTS_TABLE)
        cursor.execute(_SUBMISSIONS_TABLE)
        cursor.execute(_CERTIFICATE_TEMPLATES_TABLE)
        cursor.execute(_CERTIFICATES_TABLE)
        cursor.execute(_CUSTOM_DASHBOARDS_TABLE)
        cursor.execute(_CREATE_INDEX_EMAIL)
        cursor.execute(_CREATE_INDEX_LOGS_USER)
        cursor.execute(_CREATE_INDEX_LOGS_ACTION)
        cursor.execute(_CREATE_INDEX_LOGS_TS)
        cursor.execute(_CREATE_INDEX_COURSES_CODE)
        cursor.execute(_CREATE_INDEX_COURSES_CATEGORY)
        cursor.execute(_CREATE_INDEX_ENROLLMENTS_USER)
        cursor.execute(_CREATE_INDEX_MODULES_COURSE)
        cursor.execute(_CREATE_INDEX_MATERIALS_MODULE)
        cursor.execute(_CREATE_INDEX_ASSIGNMENTS_COURSE)
        cursor.execute(_CREATE_INDEX_SUBMISSIONS_ASSIGNMENT)
        cursor.execute(_CREATE_INDEX_SUBMISSIONS_USER)
        cursor.execute(_CREATE_INDEX_CERTS_USER)
        cursor.execute(_CREATE_INDEX_CERTS_COURSE)
        cursor.execute(_CREATE_INDEX_DASHBOARDS_VISIBLE)
        conn.commit()
    finally:
        conn.close()


@contextmanager
def get_db():
    """Context manager that yields a sqlite3 connection with row_factory set.

    Usage::

        with get_db() as conn:
            cursor = conn.execute(
                "SELECT * FROM users WHERE email = ?", (email,)
            )
            row = cursor.fetchone()
    """
    conn = sqlite3.connect(_DB_PATH)
    conn.row_factory = sqlite3.Row  # dict-like access on rows
    conn.execute("PRAGMA journal_mode=WAL;")
    conn.execute("PRAGMA foreign_keys=ON;")
    try:
        yield conn
        conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()
