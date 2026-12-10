import os

from flask import jsonify, render_template

from . import create_app

APP_ENV = os.getenv("APP_ENV", "default")
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")

app = create_app(APP_ENV)


@app.route("/")
def index():
    return render_template("index.html", environment=APP_ENV, version=APP_VERSION)


@app.route("/health")
def health():
    return jsonify({"status": "healthy"}), 200


@app.route("/api/v1/status")
def status():
    return jsonify(
        {
            "service": "Flask DevSecOps App",
            "version": APP_VERSION,
            "environment": APP_ENV,
        }
    )


@app.after_request
def security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Content-Security-Policy"] = "default-src 'self'"
    return response
