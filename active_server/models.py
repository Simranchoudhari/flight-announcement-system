# models.py
# This file contains the data models for the application.
from flask_pymongo import PyMongo
from dataclasses import dataclass, field
from datetime import datetime
import uuid

# Initialize PyMongo for the database connection
mongo = PyMongo()

@dataclass
class Flight:
    """Represents a flight entry."""
    # Non-default arguments must come first
    flight_number: str
    destination: str
    gate: str
    status: str
    scheduled_time: datetime
    
    # Default arguments follow
    actual_time: datetime = None
    created_at: datetime = field(default_factory=datetime.utcnow)

@dataclass
class Announcement:
    """Represents a flight announcement."""
    # Non-default arguments must come first
    flight_number: str
    message: str

    # Default arguments follow
    announcement_id: str = field(default_factory=lambda: str(uuid.uuid4()))
    timestamp: datetime = field(default_factory=datetime.utcnow)
    processed: bool = False
    is_active: bool = True

@dataclass
class ServerStatus:
    """Represents the status of a server (active or passive)."""
    # Non-default arguments must come first
    server_id: str
    server_type: str
    last_heartbeat: datetime
    
    # Default arguments follow
    is_active: bool = True
    created_at: datetime = field(default_factory=datetime.utcnow)

def get_db():
    """Returns the MongoDB database instance."""
    return mongo.db

def get_collection(collection_name):
    """Returns a specific collection from the database."""
    return mongo.db[collection_name]
