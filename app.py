import logging
import os
import time

import psycopg
from flask import Flask, g, jsonify, request
from psycopg.rows import dict_row

app = Flask(__name__)
app.logger.setLevel(logging.INFO)

DATABASE_URL = os.getenv("DATABASE_URL")


@app.before_request
def start_request_timer():
    g.request_start_time = time.perf_counter()


@app.after_request
def log_request(response):
    duration_ms = (
        time.perf_counter() - g.request_start_time
    ) * 1000

    app.logger.info(
        "method=%s path=%s status=%s duration_ms=%.2f",
        request.method,
        request.path,
        response.status_code,
        duration_ms
    )

    return response


def get_connection():
    return psycopg.connect(DATABASE_URL, row_factory=dict_row)


def initialize_database():
    for attempt in range(10):
        try:
            with get_connection() as conn, conn.cursor() as cur:
                cur.execute("""
                    CREATE TABLE IF NOT EXISTS notes (
                        id SERIAL PRIMARY KEY,
                        content TEXT NOT NULL,
                        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    )
                """)
            print("Database initialized successfully.")
            return

        except psycopg.OperationalError as error:
            print(
                f"Database not ready. Attempt "
                f"{attempt + 1}/10: {error}"
            )
            time.sleep(3)

    raise RuntimeError(
        "Could not connect to PostgreSQL after 10 attempts."
    )


@app.route("/")
def home():
    return jsonify({"message": "Welcome to DevDeploy Notes App!"})


@app.route("/notes", methods=["GET"])
def get_notes():
    with get_connection() as conn, conn.cursor() as cur:
        cur.execute(
            "SELECT id, content, created_at FROM notes ORDER BY id"
        )
        notes = cur.fetchall()

    return jsonify({"notes": notes})


@app.route("/notes", methods=["POST"])
def add_note():
    data = request.get_json(silent=True) or {}
    content = data.get("content")

    if not isinstance(content, str) or not content.strip():
        return jsonify({"error": "Note content is required."}), 400

    with get_connection() as conn, conn.cursor() as cur:
        cur.execute(
            """
            INSERT INTO notes (content)
            VALUES (%s)
            RETURNING id, content, created_at
            """,
            (content.strip(),)
        )
        note = cur.fetchone()

    return jsonify({
        "message": "Note created successfully.",
        "note": note
    }), 201


@app.route("/health")
def health():
    try:
        with get_connection() as conn, conn.cursor() as cur:
            cur.execute("SELECT 1")
            cur.fetchone()

        return jsonify({
            "status": "ok",
            "database": "connected"
        }), 200

    except psycopg.Error:
        app.logger.exception(
            "Health check failed: database unavailable"
        )

        return jsonify({
            "status": "error",
            "database": "unavailable"
        }), 503


if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=8000)
