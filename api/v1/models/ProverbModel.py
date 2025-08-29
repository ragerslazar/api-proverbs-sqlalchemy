from api.v1.extensions import db

class ProverbModel(db.Model):
    __tablename__ = "proverbs"
    id_proverb = db.Column(db.Integer, primary_key=True, autoincrement=True)
    proverb = db.Column(db.String(1000), nullable = False)
    author = db.Column(db.String(150), nullable = False)

    def __init__(self, proverb, author):
        self.proverb = proverb
        self.author = author