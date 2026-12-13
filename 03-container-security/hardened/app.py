from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "application": "PayBridge Payroll API",
        "environment": "Security Lab",
        "status": "running"
    })

@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    })

@app.route("/payroll")
def payroll():
    return jsonify({
        "employee_id": "DEMO-001",
        "department": "Engineering",
        "payroll_status": "processed",
        "data_type": "synthetic"
    })

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=8080,
        debug=False
    )
