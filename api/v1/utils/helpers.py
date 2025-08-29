from flask import current_app

def jwt_expiration_time():
    return int(current_app.config["JWT_ACCESS_TOKEN_EXPIRES"].total_seconds())
