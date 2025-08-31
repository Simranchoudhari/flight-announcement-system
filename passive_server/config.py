# passive_server/config.py
import os

class Config:
    """Configuration class for the passive server."""
    # Use environment variables for the database URIs
    MONGO_URI = os.getenv('MONGO_URI')
    REDIS_URL = os.getenv('REDIS_URL')

    # Ensure the required variables are set to prevent errors
    if not MONGO_URI:
        raise ValueError("MONGO_URI environment variable is not set.")
    if not REDIS_URL:
        raise ValueError("REDIS_URL environment variable is not set.")
