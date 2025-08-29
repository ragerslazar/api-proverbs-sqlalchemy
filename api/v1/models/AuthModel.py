from api.v1.extensions import db, bc

class AuthModel(db.Model):
    __tablename__ = "users"

    id_user = db.Column(db.Integer, primary_key=True, autoincrement=True)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)

    def __init__(self, email, password):
        self.email = email
        self.set_password(password)

    def set_password(self, password: str) -> None:
        self.password = bc.generate_password_hash(password).decode("utf-8")

    def __repr__(self):
        return f"<User {self.email}>"
