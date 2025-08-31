import os
import requests
from flask import Flask, request, jsonify, render_template
from datetime import datetime

app = Flask(
    __name__,
    static_folder="static",
    template_folder="templates"
)

# URLs for active/passive backend servers
ACTIVE_URL = os.getenv("ACTIVE_SERVER_URL", "http://active_server:5000")
PASSIVE_URL = os.getenv("PASSIVE_SERVER_URL", "http://passive_server:5000")

# In-memory storage of scheduled announcements
scheduled_announcements = []

def check_servers():
    """Check which backend server is alive."""
    try:
        r = requests.get(f"{ACTIVE_URL}/whoami", timeout=2)
        if r.status_code == 200:
            return ACTIVE_URL
    except requests.RequestException:
        pass
    try:
        r = requests.get(f"{PASSIVE_URL}/whoami", timeout=2)
        if r.status_code == 200:
            return PASSIVE_URL
    except requests.RequestException:
        pass
    return None

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/whoami")
def whoami():
    server = check_servers()
    if server:
        server_name = "active_server" if server == ACTIVE_URL else "passive_server"
        return jsonify({"server": server_name})
    return jsonify({"error": "Both servers are down"}), 500

@app.route("/schedule_announcement", methods=["POST"])
def schedule_announcement():
    data = request.json
    required_fields = ["flight", "boarding_state", "destination_state", "message", "time"]
    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing fields"}), 400
    
    # Convert string time to datetime object
    try:
        scheduled_time = datetime.strptime(data["time"], "%Y-%m-%dT%H:%M")
    except ValueError:
        return jsonify({"error": "Invalid time format. Use YYYY-MM-DDTHH:MM"}), 400

    announcement = {
        "flight": data["flight"],
        "boarding_state": data["boarding_state"],
        "destination_state": data["destination_state"],
        "message": data["message"],
        "time": scheduled_time.strftime("%Y-%m-%d %H:%M")
    }
    scheduled_announcements.append(announcement)
    return jsonify({"status": "success", "announcement": announcement})

@app.route("/get_announcements")
def get_announcements():
    # Return all scheduled announcements
    return jsonify({"announcements": scheduled_announcements})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
import os
import requests
from flask import Flask, request, jsonify, render_template
from datetime import datetime

app = Flask(
    __name__,
    static_folder="static",
    template_folder="templates"
)

# URLs for active/passive backend servers
ACTIVE_URL = os.getenv("ACTIVE_SERVER_URL", "http://active_server:5000")
PASSIVE_URL = os.getenv("PASSIVE_SERVER_URL", "http://passive_server:5000")

# In-memory storage of scheduled announcements
scheduled_announcements = []

def check_servers():
    """Check which backend server is alive."""
    try:
        r = requests.get(f"{ACTIVE_URL}/whoami", timeout=2)
        if r.status_code == 200:
            return ACTIVE_URL
    except requests.RequestException:
        pass
    try:
        r = requests.get(f"{PASSIVE_URL}/whoami", timeout=2)
        if r.status_code == 200:
            return PASSIVE_URL
    except requests.RequestException:
        pass
    return None

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/whoami")
def whoami():
    server = check_servers()
    if server:
        server_name = "active_server" if server == ACTIVE_URL else "passive_server"
        return jsonify({"server": server_name})
    return jsonify({"error": "Both servers are down"}), 500

@app.route("/schedule_announcement", methods=["POST"])
def schedule_announcement():
    data = request.json
    required_fields = ["flight", "boarding_state", "destination_state", "message", "time"]
    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing fields"}), 400
    
    # Convert string time to datetime object
    try:
        scheduled_time = datetime.strptime(data["time"], "%Y-%m-%dT%H:%M")
    except ValueError:
        return jsonify({"error": "Invalid time format. Use YYYY-MM-DDTHH:MM"}), 400

    announcement = {
        "flight": data["flight"],
        "boarding_state": data["boarding_state"],
        "destination_state": data["destination_state"],
        "message": data["message"],
        "time": scheduled_time.strftime("%Y-%m-%d %H:%M")
    }
    scheduled_announcements.append(announcement)
    return jsonify({"status": "success", "announcement": announcement})

@app.route("/get_announcements")
def get_announcements():
    # Return all scheduled announcements
    return jsonify({"announcements": scheduled_announcements})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
import os
import requests
from flask import Flask, request, jsonify, render_template
from datetime import datetime

app = Flask(
    __name__,
    static_folder="static",
    template_folder="templates"
)

# URLs for active/passive backend servers
ACTIVE_URL = os.getenv("ACTIVE_SERVER_URL", "http://active_server:5000")
PASSIVE_URL = os.getenv("PASSIVE_SERVER_URL", "http://passive_server:5000")

# In-memory storage of scheduled announcements
scheduled_announcements = []

def check_servers():
    """Check which backend server is alive."""
    try:
        r = requests.get(f"{ACTIVE_URL}/whoami", timeout=2)
        if r.status_code == 200:
            return ACTIVE_URL
    except requests.RequestException:
        pass
    try:
        r = requests.get(f"{PASSIVE_URL}/whoami", timeout=2)
        if r.status_code == 200:
            return PASSIVE_URL
    except requests.RequestException:
        pass
    return None

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/whoami")
def whoami():
    server = check_servers()
    if server:
        server_name = "active_server" if server == ACTIVE_URL else "passive_server"
        return jsonify({"server": server_name})
    return jsonify({"error": "Both servers are down"}), 500

@app.route("/schedule_announcement", methods=["POST"])
def schedule_announcement():
    data = request.json
    required_fields = ["flight", "boarding_state", "destination_state", "message", "time"]
    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing fields"}), 400
    
    # Convert string time to datetime object
    try:
        scheduled_time = datetime.strptime(data["time"], "%Y-%m-%dT%H:%M")
    except ValueError:
        return jsonify({"error": "Invalid time format. Use YYYY-MM-DDTHH:MM"}), 400

    announcement = {
        "flight": data["flight"],
        "boarding_state": data["boarding_state"],
        "destination_state": data["destination_state"],
        "message": data["message"],
        "time": scheduled_time.strftime("%Y-%m-%d %H:%M")
    }
    scheduled_announcements.append(announcement)
    return jsonify({"status": "success", "announcement": announcement})

@app.route("/get_announcements")
def get_announcements():
    # Return all scheduled announcements
    return jsonify({"announcements": scheduled_announcements})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
import os
import requests
from flask import Flask, request, jsonify, render_template
from datetime import datetime

app = Flask(
    __name__,
    static_folder="static",
    template_folder="templates"
)

# URLs for active/passive backend servers
ACTIVE_URL = os.getenv("ACTIVE_SERVER_URL", "http://active_server:5000")
PASSIVE_URL = os.getenv("PASSIVE_SERVER_URL", "http://passive_server:5000")

# In-memory storage of scheduled announcements
scheduled_announcements = []

def check_servers():
    """Check which backend server is alive."""
    try:
        r = requests.get(f"{ACTIVE_URL}/whoami", timeout=2)
        if r.status_code == 200:
            return ACTIVE_URL
    except requests.RequestException:
        pass
    try:
        r = requests.get(f"{PASSIVE_URL}/whoami", timeout=2)
        if r.status_code == 200:
            return PASSIVE_URL
    except requests.RequestException:
        pass
    return None

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/whoami")
def whoami():
    server = check_servers()
    if server:
        server_name = "active_server" if server == ACTIVE_URL else "passive_server"
        return jsonify({"server": server_name})
    return jsonify({"error": "Both servers are down"}), 500

@app.route("/schedule_announcement", methods=["POST"])
def schedule_announcement():
    data = request.json
    required_fields = ["flight", "boarding_state", "destination_state", "message", "time"]
    if not all(field in data for field in required_fields):
        return jsonify({"error": "Missing fields"}), 400
    
    # Convert string time to datetime object
    try:
        scheduled_time = datetime.strptime(data["time"], "%Y-%m-%dT%H:%M")
    except ValueError:
        return jsonify({"error": "Invalid time format. Use YYYY-MM-DDTHH:MM"}), 400

    announcement = {
        "flight": data["flight"],
        "boarding_state": data["boarding_state"],
        "destination_state": data["destination_state"],
        "message": data["message"],
        "time": scheduled_time.strftime("%Y-%m-%d %H:%M")
    }
    scheduled_announcements.append(announcement)
    return jsonify({"status": "success", "announcement": announcement})

@app.route("/get_announcements")
def get_announcements():
    # Return all scheduled announcements
    return jsonify({"announcements": scheduled_announcements})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
