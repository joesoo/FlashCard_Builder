import os

from flask_cors import CORS
from flaskmcp import create_app

from config import Config
from db.schema import init_db
from routes.health import health_bp
from routes.flashcards import flashcards_bp

app = create_app()
app.config.from_object(Config)
init_db()

import mcp.server  # noqa: E402, F401 - registers MCP tools

CORS(app, resources={"/*": {"origins": Config.CORS_ORIGINS}})


app.register_blueprint(health_bp, url_prefix="/api/health")
app.register_blueprint(flashcards_bp, url_prefix="/api")

if __name__ == "__main__":
    app.run(debug=True, port=int(os.getenv("PORT", 5000)))
