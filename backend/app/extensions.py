from flask_jwt_extended import JWTManager

jwt = JWTManager()

# In-memory token blocklist (for logout).
# In production, replace with Redis or a DB table.
BLOCKLIST = set()


@jwt.token_in_blocklist_loader
def _check_if_token_revoked(_jwt_header, jwt_payload):
    jti = jwt_payload["jti"]
    return jti in BLOCKLIST
