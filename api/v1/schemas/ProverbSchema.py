from api.v1.models.ProverbModel import ProverbModel
from api.v1.extensions import ma

class ProverbSchema(ma.SQLAlchemyAutoSchema):
    class Meta:
        model = ProverbModel