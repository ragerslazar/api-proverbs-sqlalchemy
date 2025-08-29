from api.v1.models.AuthModel import AuthModel
from api.v1.extensions import ma
from marshmallow import fields, validate

class AuthSchema(ma.SQLAlchemyAutoSchema):
    email = fields.Email(required=True, validate=validate.Length(max=255))

    class Meta:
        model = AuthModel