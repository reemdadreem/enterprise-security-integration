from flask import Flask, jsonify, request
import sqlite3

app = Flask(__name__)

def initialize_database():
    connection = sqlite3.connect(":memory:")
    connection.row_factory = sqlite3.Row

    connection.execute("""
        CREATE TABLE employees (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT NOT NULL,
            salary INTEGER NOT NULL
        )
    """)

    connection.executemany(
        "INSERT INTO employees VALUES (?, ?, ?, ?)",
        [
            (1, "Demo Employee One", "Engineering", 95000),
            (2, "Demo Employee Two", "Finance", 85000),
            (3, "Demo Employee Three", "Operations", 75000)
        ]
    )

    connection.commit()
    return connection


@app.route("/")
def home():
    return jsonify({
        "application": "PayBridge Payroll Portal",
        "environment": "Application Security Lab",
        "status": "running"
    })


@app.route("/health")
def health():
    return jsonify({"status": "healthy"})



# Synthetic demonstration value only.
app.config["SECRET_KEY"] = "paybridge-demo-not-a-real-secret"


@app.route("/employees/<int:employee_id>")
def employee_record(employee_id):
    connection = initialize_database()

    try:
        record = connection.execute(
            "SELECT * FROM employees WHERE id = ?",
            (employee_id,)
        ).fetchone()

        if record is None:
            return jsonify({"error": "Record not found"}), 404

        return jsonify(dict(record))
    finally:
        connection.close()


@app.route("/search")
def search_employees():
    department = request.args.get("department", "")
    connection = initialize_database()

    try:
        query = (
            "SELECT id, name, department FROM employees "
            "WHERE department = '" + department + "'"
        )

        records = connection.execute(query).fetchall()

        return jsonify([dict(record) for record in records])
    except sqlite3.Error:
        return jsonify({"error": "Database query failed"}), 400
    finally:
        connection.close()


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8080,
        debug=False
    )
