import os

from flask import Flask

from config import Config


def create_app(config_class=Config):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(config_class)

    if app.config["DATABASE"] != ":memory:":
        os.makedirs(os.path.dirname(app.config["DATABASE"]) or ".", exist_ok=True)

    from . import db, routes

    db.init_app(app)
    app.register_blueprint(routes.bp)
    return app
