import os
import secrets


class Config:
    # Read from the environment; fall back to a random key so nothing secret is hardcoded.
    SECRET_KEY = os.environ.get("SECRET_KEY") or secrets.token_hex(32)
    TESTING = False
    DEBUG = False


class DevelopmentConfig(Config):
    DEBUG = True


class TestingConfig(Config):
    TESTING = True


class ProductionConfig(Config):
    SESSION_COOKIE_SECURE = True
    SESSION_COOKIE_HTTPONLY = True
    SESSION_COOKIE_SAMESITE = "Lax"


CONFIGS = {
    "development": DevelopmentConfig,
    "testing": TestingConfig,
    "production": ProductionConfig,
    "default": DevelopmentConfig,
}


def get_config(name):
    return CONFIGS.get(name, CONFIGS["default"])
