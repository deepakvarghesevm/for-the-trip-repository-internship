from flask import Flask

from config import Config
from app.routes.health import health_bp


def create_app(config_object: object = Config) -> Flask:
    """Create and configure the Flask application."""
    app = Flask(__name__)
    app.config.from_object(config_object)
    app.register_blueprint(health_bp, url_prefix="/api")
    return app
