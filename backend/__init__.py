from flask import Flask
from backend.config import Config
from backend.extensions import db, cors, migrate ,jwt, ma, admin
from backend.routes import api_bp
import logging
import sys

formatter = logging.Formatter(
        '[%(asctime)s] %(levelname)s in %(module)s: %(message)s'
    )

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    for handler in app.logger.handlers[:]:  # Iterate over a copy of the list
        app.logger.removeHandler(handler)

    stream_handler = logging.StreamHandler(sys.stdout)
    stream_handler.setLevel(logging.DEBUG)
    stream_handler.setFormatter(formatter)

    app.logger.addHandler(stream_handler)
    app.logger.setLevel(logging.DEBUG)

    # Initialize extensions
    db.init_app(app)
    jwt.init_app(app)
    cors.init_app(app,supports_credentials=True,resources={r"/*": {"origins": "*"}})
    migrate.init_app(app, db)
    ma.init_app(app)
    admin.init_app(app)

    app.register_blueprint(api_bp)

    return app
