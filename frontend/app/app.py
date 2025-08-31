import os
import requests
from flask import Flask, request, jsonify, send_from_directory

app = Flask(__name__, static_folder="static", template_folder="templates")

# Backend URLs in Docker network
ACTIVE_URL = os.getenv("ACTIVE_SERVER_URL", "http://active_server:5000")
PASSIVE_URL = os.getenv("PASSIVE_SERVER_URL", "http://passive_server:5000")

def check_servers():
    try:
        r = requests.get(f"{ACTIVE_URL}/whoami", timeout=2)
        if r.status_code == 200:
            return ACTIVE_URL
    except:
        pass
    try:
        r = requests.get(f"{PASSIVE_URL}/whoami", timeout=2)
        if r.status_code == 200:
            return PASSIVE_URL
    except:
        pass
    return None

@app.route("/")
def index():
    return send_from_directory("templates", "index.html")

# Proxy API calls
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
    except:
        return jsonify({"error": "Failed to reach backend server"}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
