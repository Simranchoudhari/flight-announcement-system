import os
import requests
from flask import Flask, request, jsonify, render_template

app = Flask(
    __name__,
    static_folder="static",
    template_folder="templates"
)

# URLs for active/passive backend servers
ACTIVE_URL = os.getenv("ACTIVE_SERVER_URL", "http://active_server:5000")
PASSIVE_URL = os.getenv("PASSIVE_SERVER_URL", "http://passive_server:5000")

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

@app.route("/add_call", methods=["POST"])
def add_call():
    data = request.json
    server = check_servers()
    if not server:
        return jsonify({"error": "Both servers are down"}), 500
    try:
        r = requests.post(f"{server}/add_call", json=data, timeout=5)
        return r.json()
    except requests.RequestException:
        return jsonify({"error": "Failed to reach the backend server"}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
