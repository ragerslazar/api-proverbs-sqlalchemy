from flask import Blueprint, request
from flask_jwt_extended import jwt_required
from ..services.ProverbService import ProverbService

routes_proverbs = Blueprint("routes_proverbs", __name__)

@routes_proverbs.route("/<int:proverb_id>", methods=["GET"])
def get_proverb_by_id(proverb_id):
    return ProverbService.get_proverb_by_id(proverb_id)

@routes_proverbs.route("/", methods=["POST"])
@jwt_required()
def add_proverb():
    data = request.get_json()
    return ProverbService.add_proverb(data)

@routes_proverbs.route("/", methods=["GET"])
def get_all_proverbs():
    return ProverbService.get_all_proverb()

@routes_proverbs.route("/<int:proverb_id>", methods=["DELETE"])
@jwt_required()
def delete_proverb_by_id(proverb_id):
    return ProverbService.delete_proverb_by_id(proverb_id)

@routes_proverbs.route("/<int:proverb_id>", methods=["PUT"])
@jwt_required()
def update_proverb_by_id(proverb_id):
    data = request.get_json()
    return ProverbService.update_proverb_by_id(data, proverb_id)