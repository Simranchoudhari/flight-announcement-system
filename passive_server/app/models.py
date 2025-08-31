from flask_pymongo import PyMongo

# We're creating a PyMongo instance here, but not initializing it yet.
# This is a standard pattern for Flask extensions. The PyMongo instance
# will be initialized later in app.py with app.py's config.
mongo = PyMongo()

# --- The following classes are for documentation purposes and are not
# --- directly used as models by Flask-PyMongo. They define the data structure
# --- and are good practice for clarity.

class Flight:
    """
    Represents a flight document in the MongoDB 'flights' collection.
    """
    def __init__(self, **kwargs):
        self.flight_number = kwargs.get('flight_number')
        self.airline = kwargs.get('airline')
        self.departure_time = kwargs.get('departure_time')
        self.arrival_time = kwargs.get('arrival_time')
        self.gate = kwargs.get('gate')
        self.status = kwargs.get('status', 'SCHEDULED')
        self.origin = kwargs.get('origin')
        self.destination = kwargs.get('destination')
        self.created_at = kwargs.get('created_at')
        self.updated_at = kwargs.get('updated_at')

class Announcement:
    """
    Represents an announcement document in the MongoDB 'announcements' collection.
    """
    def __init__(self, **kwargs):
        self.flight_id = kwargs.get('flight_id')
        self.announcement_type = kwargs.get('announcement_type')
        self.scheduled_time = kwargs.get('scheduled_time')
        self.status = kwargs.get('status', 'PENDING')
        self.languages = kwargs.get('languages', ['english', 'hindi', 'local_boarding', 'local_arrival'])
        self.message = kwargs.get('message')
        self.created_at = kwargs.get('created_at')
        self.executed_at = kwargs.get('executed_at')

class ServerStatus:
    """
    Represents a server status document in the MongoDB 'server_status' collection.
    """
    def __init__(self, **kwargs):
        self.server_type = kwargs.get('server_type')
        self.is_active = kwargs.get('is_active', False)
        self.last_heartbeat = kwargs.get('last_heartbeat')
        self.created_at = kwargs.get('created_at')
