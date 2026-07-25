import os

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

class Config:
    SECRET_KEY = "5a999ed9396d7fc3047b0f690f1dad19ea5f3e5c1b53d296172912a5d3ec4853"

    SQLALCHEMY_DATABASE_URI = f"sqlite:///{os.path.join(BASE_DIR, 'voting.db')}"

    SQLALCHEMY_TRACK_MODIFICATIONS = False