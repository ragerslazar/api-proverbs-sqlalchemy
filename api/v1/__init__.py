from .routes.ProverbRoute import routes_proverbs
from .routes.AuthRoute import auth_routes

def register_blueprints(app):
    app.register_blueprint(routes_proverbs, url_prefix="/api/v1/proverbs")
    app.register_blueprint(auth_routes, url_prefix="/api/v1/auth")