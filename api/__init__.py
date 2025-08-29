from flask import Flask, jsonify
from .v1 import register_blueprints
from config import Config
from api.v1.extensions import db, ma, bc, jwt

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    ma.init_app(app)
    bc.init_app(app)
    jwt.init_app(app)

    with app.app_context():
        db.create_all()

    @app.route("/")
    def home():
        return jsonify({"message": "index"}), 200

    register_blueprints(app)
    return app
