"""
WSGI entry point for production deployment.
Used by Gunicorn: gunicorn wsgi:app
"""
import os
import sys

# Ensure project root is on path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from webapp.app import create_app

app = create_app()

# Production config
app.config["ENV"] = os.environ.get("FLASK_ENV", "production")
app.config["DEBUG"] = False
app.config["TESTING"] = False

# Security headers
@app.after_request
def add_security_headers(response):
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "SAMEORIGIN"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    return response

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
