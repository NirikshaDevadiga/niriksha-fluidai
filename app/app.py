from flask import Flask
import os
import psycopg2

app = Flask(__name__)


def database_connection():
    return psycopg2.connect(
        host=os.getenv("DATABASE_HOST", "database"),
        database=os.getenv("DATABASE_NAME", "simpleapp"),
        user=os.getenv("DATABASE_USER", "simpleapp"),
        password=os.getenv("DATABASE_PASSWORD", "simpleapp")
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


app.run(host="0.0.0.0", port=8000)