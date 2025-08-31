# config.py
import os
from dotenv import load_dotenv

# Load environment variables from .env file if it exists
# This is useful for local development outside of Docker
load_dotenv()

class Config:
    """Base configuration class."""
    # This is the correct variable name for Flask-PyMongo.
    # It reads the DATABASE_URL environment variable from docker-compose.yml
    # and assigns it to MONGO_URI, which is what the library expects.
    MONGO_URI = os.environ.get('DATABASE_URL')
    
    REDIS_URL = os.environ.get('REDIS_URL')
    SECRET_KEY = os.environ.get('SECRET_KEY', 'a-very-secret-key')
    CELERY_BROKER_URL = os.environ.get('CELERY_BROKER_URL')
    CELERY_RESULT_BACKEND = os.environ.get('CELERY_RESULT_BACKEND')
    FLASK_ENV = os.environ.get('FLASK_ENV', 'development')
    SERVER_PORT = os.environ.get('SERVER_PORT')
    ACTIVE_SERVER_URL = os.environ.get('ACTIVE_SERVER_URL')
    PASSIVE_SERVER_URL = os.environ.get('PASSIVE_SERVER_URL')
