import os
import hmac
from flask import Flask, jsonify, request
import sqlite3

app = Flask(__name__)


def authenticated_employee():
    authorization = request.headers.get(
        "Authorization", ""
    )

    scheme, _, token = authorization.partition(" ")

    if scheme.lower() != "bearer" or not token:
        return None

    for employee_id in (1, 2, 3):
        expected = os.environ.get(
            f"EMPLOYEE_{employee_id}_TOKEN", ""
        )

        if expected and hmac.compare_digest(
            token.encode("utf-8"),
            expected.encode("utf-8")
        ):
            return employee_id

    return None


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





@app.route("/employees/<int:employee_id>")
def employee_record(employee_id):
    identity = authenticated_employee()

    if identity is None:
        return jsonify({
            "error": "Authentication required"
        }), 401, {"WWW-Authenticate": "Bearer"}

    if identity != employee_id:
        return jsonify({
            "error": "Access forbidden"
        }), 403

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
    identity = authenticated_employee()

    if identity is None:
        return jsonify({
            "error": "Authentication required"
        }), 401, {"WWW-Authenticate": "Bearer"}

    department = request.args.get("department", "")
    connection = initialize_database()

    try:
        records = connection.execute(
            "SELECT id, name, department FROM employees "
            "WHERE department = ?",
            (department,)
        ).fetchall()

        return jsonify([dict(record) for record in records])

    except sqlite3.Error:
        return jsonify({"error": "Database query failed"}), 400

    finally:
        connection.close()




@app.after_request
def apply_security_headers(response):
    response.headers["Content-Security-Policy"] = (
        "default-src 'none'; "
        "frame-ancestors 'none'; "
        "base-uri 'none'; "
        "form-action 'none'"
    )
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "no-referrer"
    response.headers["Cache-Control"] = "no-store"
    return response


