from contextlib import contextmanager
import psycopg
from psycopg.rows import dict_row
from flask import current_app


def get_connection(config=None):
    cfg = config or current_app.config
    return psycopg.connect(
        host=cfg["DB_HOST"],
        port=cfg["DB_PORT"],
        dbname=cfg["DB_NAME"],
        user=cfg["DB_USER"],
        password=cfg["DB_PASSWORD"],
        sslmode=cfg.get("DB_SSLMODE", "require"),
        row_factory=dict_row,
    )


@contextmanager
def get_cursor(config=None, commit=False):
    conn = get_connection(config=config)
    try:
        with conn.cursor() as cur:
            yield cur
        if commit:
            conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()