import os
from datetime import timedelta
from dotenv import load_dotenv

BASEDIR = os.path.abspath(os.path.dirname(__file__))
load_dotenv(os.path.join(BASEDIR, './.env'))

class Config:
    login = os.getenv("DB_LOGIN")
    password = os.getenv("DB_PASSWORD")
    host = os.getenv("HOST")
    port = os.getenv("PORT")
    db_name = os.getenv("DB_NAME")
    SQLALCHEMY_DATABASE_URI = f"postgresql://{login}:{password}@{host}:{port}/{db_name}"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY")
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(seconds=10800)