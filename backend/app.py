import os

from flask import Flask
from flask_cors import CORS

from config import Config
from routes.health import health_bp

app = Flask(__name__)
app.config.from_object(Config)

CORS(app, resources={"/*": {"origins": Config.CORS_ORIGINS}})

app.register_blueprint(health_bp, url_prefix="/api")

if __name__ == "__main__":
    app.run(debug=True, port=int(os.getenv("PORT", 5000)))
