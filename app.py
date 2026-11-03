
from flask import Flask, jsonify, render_template
from datetime import datetime
import os

app = Flask(__name__)

# Application configuration
APP_NAME = os.getenv("APP_NAME", "Python Docker Application")
APP_VERSION = os.getenv("APP_VERSION", "1.0")
APP_ENV = os.getenv("APP_ENV", "development")

# Simple in-memory request counter
request_count = 0


@app.route("/")
def home():
    global request_count
    request_count += 1

    return render_template(
        "index.html",
        app_name=APP_NAME,
        app_version=APP_VERSION,
        app_env=APP_ENV,
        request_count=request_count
    )


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": APP_NAME,
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }), 200


@app.route("/api/info")
def info():
    return jsonify({
        "name": APP_NAME,
        "version": APP_VERSION,
        "environment": APP_ENV,
        "status": "running"
    })


@app.route("/api/stats")
def stats():
    return jsonify({
        "total_homepage_visits": request_count
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
