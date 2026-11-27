from flask import Flask
from app.config import Config


def create_app(config_object=None):
    app = Flask(__name__)
    app.config.from_object(config_object or Config)

    @app.get("/health/db")
    def health_db():
        
        from app.db import get_cursor

        with get_cursor() as cur:
            cur.execute("SELECT 1 AS ok;")
            row = cur.fetchone()
        return {"database": app.config["DB_NAME"], "status": "ok", "result": row}

    

    return app