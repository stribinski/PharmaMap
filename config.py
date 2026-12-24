import os

class Config:
    APP_NAME = "PharmaMap"
    VERSION = "0.1.0"

    SQLALCHEMY_DATABASE_URI = "sqlite:///pharmamap.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.environ.get("PHARMAMAP_SECRET_KEY") or "a_very_secret_key_for_dev"

    AUTH_USERNAME = "Ivan"

    AUTH_PASSWORD_HASH = "scrypt:32768:8:1$S4rR56gD2K1Tzyif$45459892d8bdfe04cc3345a17ea6150d00d8e5cc50073f68889a6c964b601f6d3f4770c2b9f39f621939baa2ff20c588848c7697a6ae249b1cd93af6b2340583"

    SESSION_COOKIE_HTTPONLY = True

    SESSION_COOKIE_SAMESITE = "Lax"

    SESSION_COOKIE_SECURE = (
        os.environ.get("PHARMAMAP_HTTPS") == "1"
    )