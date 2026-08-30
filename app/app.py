from flask import Flask, jsonify
import os
import psycopg2

app = Flask(name)

def database_connection():
return psycopg2.connect(
host=os.getenv("DATABASE_HOST", "database"),
database=os.getenv("DATABASE_NAME", "simpleapp"),
user=os.getenv("DATABASE_USER", "simpleapp"),
password=os.getenv("DATABASE_PASSWORD", "simpleapp")
)

def initialize_database():
connection = database_connection()
cursor = connection.cursor()

```
cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id SERIAL PRIMARY KEY,
        title VARCHAR(200) NOT NULL,
        completed BOOLEAN DEFAULT FALSE
    )
""")

cursor.execute("SELECT COUNT(*) FROM tasks")
count = cursor.fetchone()[0]

if count == 0:
    cursor.execute("""
        INSERT INTO tasks (title, completed)
        VALUES
        ('Set up Kubernetes', TRUE),
        ('Verify CI/CD pipeline', TRUE),
        ('Test application endpoint', FALSE)
    """)

connection.commit()
cursor.close()
connection.close()
```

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

```
    cursor.execute(
        "SELECT id, title, completed FROM tasks ORDER BY id"
    )

    rows = cursor.fetchall()

    cursor.close()
    connection.close()

    return jsonify([
        {
            "id": row[0],
            "title": row[1],
            "completed": row[2]
        }
        for row in rows
    ])

except Exception as error:
    return jsonify({
        "error": str(error)
    }), 500
```

initialize_database()

app.run(host="0.0.0.0", port=8000)