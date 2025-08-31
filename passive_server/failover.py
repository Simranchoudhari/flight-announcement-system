import os
import time
import threading
import requests
from datetime import datetime, timedelta
# We no longer need to import from models as we'll use the PyMongo object directly.
# from models import ServerStatus, db

class FailoverManager:
    def __init__(self, app, redis_client, mongo):
        """
        Initializes the FailoverManager.
        
        Args:
            app (Flask): The Flask application instance.
            redis_client (redis.client.Redis): The Redis client for heartbeats.
            mongo (flask_pymongo.PyMongo): The PyMongo object for database operations.
        """
        self.app = app
        self.redis_client = redis_client
        self.mongo = mongo  # Store the PyMongo object
        self.is_active = False
        self.active_server_url = os.environ.get('ACTIVE_SERVER_URL', 'http://active_server:5001')
        self.health_check_interval = 10  # seconds
        self.failover_threshold = 30  # seconds
        self.is_running = False
        
    def start(self):
        """Start failover monitoring"""
        if not self.is_running:
            self.is_running = True
            thread = threading.Thread(target=self._monitor_active_server, daemon=True)
            thread.start()
    
    def _monitor_active_server(self):
        """Monitor active server health"""
        consecutive_failures = 0
        
        while self.is_running:
            try:
                # Check Redis for active server status
                active_status = self.redis_client.get('active_server_status')
                active_timestamp = self.redis_client.get('active_server_timestamp')
                
                if active_status and active_timestamp:
                    # Check if timestamp is recent
                    timestamp = datetime.fromisoformat(active_timestamp.decode())
                    time_diff = (datetime.utcnow() - timestamp).total_seconds()
                    
                    if time_diff <= self.failover_threshold:
                        # Active server is healthy
                        if self.is_active:
                            print("Active server recovered - stepping down")
                            self._step_down()
                        consecutive_failures = 0
                    else:
                        consecutive_failures += 1
                else:
                    consecutive_failures += 1
                
                # Try direct health check as backup
                try:
                    response = requests.get(f"{self.active_server_url}/health", timeout=5)
                    if response.status_code == 200:
                        if self.is_active:
                            print("Active server recovered - stepping down")
                            self._step_down()
                        consecutive_failures = 0
                except:
                    consecutive_failures += 1
                
                # Trigger failover if needed
                if consecutive_failures >= 3 and not self.is_active:
                    print("Active server failed - taking over")
                    self._take_over()
                
            except Exception as e:
                print(f"Failover monitoring error: {e}")
            
            time.sleep(self.health_check_interval)
    
    def _take_over(self):
        """Take over as active server"""
        try:
            with self.app.app_context():
                # Update database status using the mongo object directly
                # Set active server to inactive and passive to active
                self.mongo.db.server_status.update_one(
                    {'server_type': 'active'},
                    {'$set': {'is_active': False}},
                    upsert=True
                )
                self.mongo.db.server_status.update_one(
                    {'server_type': 'passive'},
                    {'$set': {'is_active': True, 'last_heartbeat': datetime.utcnow()}},
                    upsert=True
                )
                
                self.is_active = True
                print("Successfully took over as active server")
                
        except Exception as e:
            print(f"Error during takeover: {e}")
    
    def _step_down(self):
        """Step down from active role"""
        try:
            with self.app.app_context():
                # Update database status using the mongo object directly
                # Set active server back to active and passive to inactive
                self.mongo.db.server_status.update_one(
                    {'server_type': 'active'},
                    {'$set': {'is_active': True, 'last_heartbeat': datetime.utcnow()}},
                    upsert=True
                )
                self.mongo.db.server_status.update_one(
                    {'server_type': 'passive'},
                    {'$set': {'is_active': False}},
                    upsert=True
                )
                
                self.is_active = False
                print("Successfully stepped down to passive role")
                
        except Exception as e:
            print(f"Error during step down: {e}")
