from flask import Flask
import os
import psycopg2

app = Flask(__name__)


def database_connection():
    return psycopg2.connect(
        host=os.getenv("DATABASE_HOST", "database"),
        database=os.getenv("DATABASE_NAME", "niriksha-fluidai"),
        user=os.getenv("DATABASE_USER", "niriksha-fluidai"),
        password=os.getenv("DATABASE_PASSWORD", "niriksha-fluidai")
    )


@app.route("/")
def home():
    return "FluidAI Assignment. Hello from my Kubernetes application! CI/CD verified."


@app.route("/health")
def health():
    try:
        connection = database_connection()
        connection.close()
        return "OK", 200
    except Exception:
        return "Database unavailable", 503


@app.route("/tasks")
def tasks():
    try:
        connection = database_connection()
        cursor = connection.cursor()

        cursor.execute(
            "SELECT id, title, completed FROM tasks ORDER BY id"
        )

        rows = cursor.fetchall()

        cursor.close()
        connection.close()

        return {
            "tasks": [
                {
                    "id": row[0],
                    "title": row[1],
                    "completed": row[2]
                }
                for row in rows
            ]
        }, 200

    except Exception as error:
        return {
            "error": "Database query failed",
            "details": str(error)
        }, 500


app.run(host="0.0.0.0", port=8000)