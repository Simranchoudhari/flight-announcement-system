# health_check.py
import time
import threading
from datetime import datetime

class HealthChecker:
    """
    Manages health checks for the server, including heartbeats.
    This class is designed to work with a MongoDB database to update
    the server's last known heartbeat timestamp.
    """
    def __init__(self, app, mongo_db, server_type):
        """
        Initializes the HealthChecker.
        
        Args:
            app (Flask): The Flask application instance.
            mongo_db (object): The Flask-PyMongo database instance.
            server_type (str): The type of server, either 'active' or 'passive'.
        """
        self.app = app
        self.mongo_db = mongo_db
        self.server_type = server_type
        self.is_running = False
        self.heartbeat_thread = None

    def start(self):
        """Starts the background heartbeat thread."""
        if not self.is_running:
            self.is_running = True
            self.heartbeat_thread = threading.Thread(target=self._run_heartbeat, daemon=True)
            self.heartbeat_thread.start()
            print(f"Health checker for {self.server_type} server started.")
    
    def _run_heartbeat(self):
        """Periodically updates the heartbeat timestamp in MongoDB."""
        while self.is_running:
            try:
                with self.app.app_context():
                    # Update the heartbeat for this server in the `server_status` collection.
                    self.mongo_db.server_status.update_one(
                        {'server_type': self.server_type},
                        {'$set': {'last_heartbeat': datetime.utcnow()}},
                        upsert=True
                    )
            except Exception as e:
                print(f"Error updating heartbeat for {self.server_type} server: {e}")
            
            time.sleep(5)  # Update every 5 seconds
