from typing import Optional, Any

from flask import jsonify, Response
from marshmallow import ValidationError
from typeguard import typechecked

from api.v1.models.ProverbModel import ProverbModel
from api.v1.extensions import db, logger
from api.v1.schemas.ProverbSchema import ProverbSchema

class ProverbService:

    _proverb_schema: ProverbSchema = ProverbSchema()
    _proverb_schemas: ProverbSchema = ProverbSchema(many=True)

    @staticmethod
    @typechecked()
    def add_proverb(data: dict[str, str]) -> tuple[Response, int]:
        try:
            r_data: dict[str, str] = ProverbService._proverb_schema.load(data)
            new_proverb: ProverbModel = ProverbModel(**r_data)
            db.session.add(new_proverb)
            db.session.commit()
            return jsonify({"status": "success", "message": "proverb added"}), 201
        except ValidationError as e:
            return jsonify({"status": "error", "message": e.messages}), 400
        except Exception as e:
            logger.error(e, exc_info=True)
            return jsonify({"status": "error",
                            "message": "server error"}), 500

    @staticmethod
    @typechecked()
    def get_all_proverb() -> tuple[Response, int]:
        try:
            proverbs: list[ProverbModel] = ProverbModel.query.all()
            result: list[dict[str, Any]] = ProverbService._proverb_schemas.dump(proverbs)
            return jsonify(result), 200

        except Exception as e:
            logger.error(e, exc_info=True)
            return jsonify({"status": "error",
                            "message": "server error"}), 500

    @staticmethod
    @typechecked()
    def get_proverb_by_id(proverb_id: int) -> tuple[Response, int]:
        try:
            proverb: Optional[ProverbModel] = ProverbModel.query.get(proverb_id)
            if not proverb:
                return jsonify({"status": "error",
                                "message": "proverb not found"}), 404
            result: dict[str, Any] = ProverbService._proverb_schema.dump(proverb)
            return jsonify(result), 200
        except Exception as e:
            logger.error(e, exc_info=True)
            return jsonify({"status": "error",
                            "message": "server error"}), 500

    @staticmethod
    @typechecked()
    def delete_proverb_by_id(proverb_id: int) -> tuple[Response, int]:
        try:
            proverb: int = ProverbModel.query.filter_by(id_proverb=proverb_id).delete()
            if proverb == 0:
                return jsonify({"status": "error",
                                "message": "proverb not found"}), 404

            db.session.commit()
            return jsonify({"status": "success",
                            "message": f"proverb {proverb_id} deleted"}), 200

        except Exception as e:
            logger.error(e, exc_info=True)
            return jsonify({"status": "error",
                            "message": "server error"}), 500

    @staticmethod
    @typechecked()
    def update_proverb_by_id(data: dict[str, str], proverb_id: int) -> tuple[Response, int]:
        try:
            r_data: dict[str, str] = ProverbService._proverb_schema.load(data)
            proverb = ProverbModel.query.filter_by(id_proverb=proverb_id).update(
                {
                    "author": data["author"],
                    "proverb": data["proverb"]
                }
            )
            if proverb == 0:
                return jsonify({"status": "error",
                                "message": "proverb not found"}), 404
            db.session.commit()
            return jsonify({"status": "success",
                            "message": f"proverb {proverb_id} updated"}), 200
        except ValidationError as e:
            return jsonify({"status": "error", "message": e.messages}), 400
        except Exception as e:
            logger.error(e, exc_info=True)
            return jsonify({"status": "error",
                            "message": "server error"}), 500