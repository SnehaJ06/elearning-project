import os
import logging
from dotenv import load_dotenv

from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase
from werkzeug.middleware.proxy_fix import ProxyFix
from flask_login import LoginManager

# Load environment variables from .env file
load_dotenv()

# Set up logging
logging.basicConfig(level=logging.DEBUG)

# Set up database
class Base(DeclarativeBase):
    pass

db = SQLAlchemy(model_class=Base)

# Create the app
app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET", "dev-secret-key")
app.wsgi_app = ProxyFix(app.wsgi_app, x_proto=1, x_host=1)  # needed for url_for to generate with https

# Configure the database - Support both PostgreSQL and MySQL
database_url = os.environ.get("DATABASE_URL")
if database_url and database_url.startswith("mysql"):
    # For MySQL, ensure you have the correct driver
    app.config["SQLALCHEMY_DATABASE_URI"] = database_url
else:
    # Default to PostgreSQL if no specific URL provided
    app.config["SQLALCHEMY_DATABASE_URI"] = os.environ.get("DATABASE_URL")
    
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {
    "pool_recycle": 300,
    "pool_pre_ping": True,
}
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# Initialize database
db.init_app(app)

# Initialize login manager
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message_category = 'info'

# Create all tables
with app.app_context():
    # Import models
    import models  # noqa: F401
    db.create_all()
    
    # Seed the database with initial data
    try:
        from seed_data import seed_database
        seed_database()
    except Exception as e:
        app.logger.error(f"Error seeding database: {e}")

# Import user loader
from models import User

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))
