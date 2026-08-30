"""Flask application factory."""

from flask import Flask
from flask_cors import CORS
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address

from app.config import Config
from app.database import init_db
from app.extensions import jwt


def create_app():
    """Create and configure the Flask application."""

    app = Flask(__name__)

    # ── Configuration ────────────────────────────────────────────────────
    app.config["SECRET_KEY"] = Config.SECRET_KEY
    app.config["JWT_SECRET_KEY"] = Config.JWT_SECRET_KEY
    app.config["JWT_ACCESS_TOKEN_EXPIRES"] = Config.JWT_ACCESS_TOKEN_EXPIRES
    app.config["JWT_REFRESH_TOKEN_EXPIRES"] = Config.JWT_REFRESH_TOKEN_EXPIRES

    # ── Extensions ───────────────────────────────────────────────────────
    CORS(app)
    jwt.init_app(app)
    Limiter(
        app=app,
        key_func=get_remote_address,
        default_limits=["200 per minute"],
        storage_uri="memory://",
    )

    # ── Database ─────────────────────────────────────────────────────────
    init_db()

    # ── Blueprints ───────────────────────────────────────────────────────
    from app.auth.routes import auth_bp
    from app.courses.routes import courses_bp
    from app.malcolm.routes import malcolm_bp
    from app.monitoring.routes import monitoring_bp
    from app.assignments.routes import assignments_bp
    from app.certificates.routes import certificates_bp
    from app.admin.routes import admin_bp
    from app.dashboards.routes import dashboards_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(courses_bp)
    app.register_blueprint(malcolm_bp)
    app.register_blueprint(monitoring_bp)
    app.register_blueprint(assignments_bp)
    app.register_blueprint(certificates_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(dashboards_bp)

    # ── Health check ─────────────────────────────────────────────────────
    @app.route("/api/health", methods=["GET"])
    def health():
        return {"status": "ok"}, 200

    return app
