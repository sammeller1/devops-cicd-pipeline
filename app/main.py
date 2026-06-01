"""
Simple Flask application used to demonstrate the CI/CD pipeline.
"""
from flask import Flask, jsonify
import os
import datetime

app = Flask(__name__)


@app.route("/")
def index():
    return jsonify({
        "service": "devops-cicd-demo",
        "status": "healthy",
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "environment": os.getenv("ENVIRONMENT", "development"),
    })


@app.route("/health")
def health():
    return jsonify({"status": "ok"}), 200


@app.route("/ready")
def ready():
    return jsonify({"status": "ready"}), 200


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
