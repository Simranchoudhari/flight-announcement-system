from flask_pymongo import PyMongo
from datetime import datetime
from bson import ObjectId

# Initialize a PyMongo object. The database URI will be configured later
# by the Flask app using `mongo.init_app(app)`.
mongo = PyMongo()

# Conceptual classes to maintain a clear schema representation.
# These are for documentation and data validation purposes in your code,
# but they are not strictly required by PyMongo, which works with dictionaries.
# The data is still stored as BSON documents.

class Flight:
    """Represents the schema for a flight document in the 'flights' collection."""
    def __init__(self, **kwargs):
        # A unique identifier for the document. Handled by MongoDB.
        self._id = kwargs.get('_id', str(ObjectId()))
        self.flight_number = kwargs.get('flight_number')
        self.airline = kwargs.get('airline')
        self.departure_time = kwargs.get('departure_time')
        self.arrival_time = kwargs.get('arrival_time')
        self.gate = kwargs.get('gate')
        self.status = kwargs.get('status', 'SCHEDULED')
        self.origin = kwargs.get('origin')
        self.destination = kwargs.get('destination')
        self.created_at = kwargs.get('created_at', datetime.utcnow())
        self.updated_at = kwargs.get('updated_at', datetime.utcnow())

class Announcement:
    """Represents the schema for an announcement document in the 'announcements' collection."""
    def __init__(self, flight_id, announcement_type, scheduled_time, message, **kwargs):
        self._id = kwargs.get('_id', str(ObjectId()))
        # The flight_id links to a specific flight document.
        self.flight_id = flight_id
        self.announcement_type = announcement_type
        self.scheduled_time = scheduled_time
        self.message = message
        # Optional arguments with default values
        self.status = kwargs.get('status', 'PENDING')
        self.languages = kwargs.get('languages', ['english', 'hindi', 'local_boarding', 'local_arrival'])
        self.created_at = kwargs.get('created_at', datetime.utcnow())
        self.executed_at = kwargs.get('executed_at')

class ServerStatus:
    """Represents the schema for a server status document in the 'server_status' collection."""
    def __init__(self, **kwargs):
        self._id = kwargs.get('_id', str(ObjectId()))
        self.server_type = kwargs.get('server_type')
        self.is_active = kwargs.get('is_active', False)
        self.last_heartbeat = kwargs.get('last_heartbeat', datetime.utcnow())
        self.created_at = kwargs.get('created_at', datetime.utcnow())
