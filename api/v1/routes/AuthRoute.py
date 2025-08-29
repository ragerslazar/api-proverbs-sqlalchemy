from flask import Blueprint, request
from ..services.AuthService import AuthService

auth_routes = Blueprint("auth_routes", __name__)

@auth_routes.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    return AuthService.login(data)

@auth_routes.route("/register", methods=["POST"])
def register():
    data = request.get_json()
    return AuthService.register(data)