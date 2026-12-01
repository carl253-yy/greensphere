import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "change-me-in-production")
    DATABASE = os.environ.get("DATABASE", "instance/app.sqlite")


class TestConfig(Config):
    TESTING = True
    DATABASE = ":memory:"
