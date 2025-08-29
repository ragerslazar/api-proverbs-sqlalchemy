from typing import Optional

from flask import jsonify, Response
from flask_jwt_extended import create_access_token
from marshmallow import ValidationError
from typeguard import typechecked

from api.v1.extensions import bc, db, logger
from api.v1.schemas.AuthSchema import AuthSchema
from api.v1.utils.helpers import jwt_expiration_time
from ..schemas.AuthSchema import AuthModel

class AuthService:

    _auth_schema: AuthSchema = AuthSchema()

    @staticmethod
    @typechecked()
    def login(data: dict[str, str]) -> tuple[Response, int]:
        try:
            r_data: dict[str, str] = AuthService._auth_schema.load(data)

            user: Optional[AuthModel] = AuthModel.query.filter_by(email=r_data["email"]).first()
            if user and bc.check_password_hash(user.password, r_data["password"]):
                access_token: str = create_access_token(identity=r_data["email"])
                return jsonify({"status": "success",
                                "access_token": access_token,
                                "expires_in": jwt_expiration_time()}), 200
            else:
                return jsonify({"status": "error", "message": "invalid credentials"}), 401

        except ValidationError as e:
            logger.error(e, exc_info=True)
            return jsonify({"status": "error", "message": e.messages}), 400
        except Exception as e:
            logger.error(e, exc_info=True)
            return jsonify({"status": "error",
                            "message": "server error"}), 500

    @staticmethod
    @typechecked()
    def register(data: dict[str, str]) -> tuple[Response, int]:
        try:
            r_data: dict[str, str] = AuthService._auth_schema.load(data)

            user: Optional[AuthModel] = AuthModel.query.filter_by(email=r_data["email"]).first()
            if user:
                return jsonify({"status": "error", "message": "email already registered"}), 400

            new_user: AuthModel = AuthModel(**r_data)
            db.session.add(new_user)
            db.session.commit()

            return jsonify({"status": "success",
                            "message": "user registered"}), 201
        except ValidationError as e:
            return jsonify({"status": "error", "message": e.messages}), 400
        except Exception as e:
            logger.error(e, exc_info=True)
            return jsonify({"status": "error",
                            "message": "server error"}), 500