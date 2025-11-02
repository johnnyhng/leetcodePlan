from flask import Flask
from .api import api_bp
from .seed import seed_database

def create_app():
    """Create and configure an instance of the Flask application."""
    app = Flask(__name__)

    # Register the API blueprint
    # The URL prefix /api/ is handled by Nginx, so we don't need it here.
    app.register_blueprint(api_bp, url_prefix='/')

    with app.app_context():
        # Seed the database on application startup
        seed_database()

    return app

# This allows running the app directly with `flask run` for development
# or for Gunicorn to pick it up.
app = create_app()
