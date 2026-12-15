import ast
import errno
import json
import os
import urllib.request
import urllib.error
from pathlib import Path
from datetime import datetime, timezone

from app import app

results = []

def record(test_id, name, passed, observed):
    results.append({
        "test_id": test_id,
        "test": name,
        "passed": bool(passed),
        "observed": observed
    })

# Verify invalid demonstration credentials are rejected.

client = app.test_client()

response = client.get(
    "/employees/1",
    headers={
        "Authorization": "Bearer invalid-demo-credential"
    }
)

record(
    "SUP-T01",
    "Invalid credentials rejected",
    response.status_code == 401,
    response.status_code
)

# Verify the search function uses parameter binding.

tree = ast.parse(
    Path("/app/app.py").read_text()
)

search = next(
    node for node in tree.body
    if isinstance(node, ast.FunctionDef)
    and node.name == "search_employees"
)

parameterized = False

for node in ast.walk(search):
    if (
        isinstance(node, ast.Call)
        and isinstance(node.func, ast.Attribute)
        and node.func.attr == "execute"
        and len(node.args) == 2
        and isinstance(node.args[0], ast.Constant)
        and isinstance(node.args[0].value, str)
        and "WHERE department = ?" in node.args[0].value
        and isinstance(node.args[1], ast.Tuple)
        and len(node.args[1].elts) == 1
        and isinstance(node.args[1].elts[0], ast.Name)
        and node.args[1].elts[0].id == "department"
    ):
        parameterized = True

record(
    "SUP-T02",
    "SQL parameter binding verified in source",
    parameterized,
    parameterized
)

# Verify ordinary unmatched search input is handled.

token = os.environ["EMPLOYEE_1_TOKEN"]

response = client.get(
    "/search",
    query_string={"department": "Unknown Department"},
    headers={"Authorization": "Bearer " + token}
)

record(
    "SUP-T03",
    "Unmatched search returns empty result",
    response.status_code == 200
    and response.get_json() == [],
    {
        "status": response.status_code,
        "body": response.get_json()
    }
)

# Verify filesystem restrictions.

test_path = Path("/app/supplemental-test.txt")

try:
    test_path.write_text("Synthetic validation")
    test_path.unlink()

    record(
        "SUP-T04",
        "Read-only application filesystem",
        False,
        "Unexpected write success"
    )

except OSError as error:
    record(
        "SUP-T04",
        "Read-only application filesystem",
        error.errno == errno.EROFS,
        {
            "errno": error.errno,
            "message": error.strerror
        }
    )

# Verify approved temporary storage works.

temp_path = Path("/tmp/supplemental-test.txt")

try:
    temp_path.write_text("Synthetic validation")

    valid = (
        temp_path.read_text()
        == "Synthetic validation"
    )

    temp_path.unlink()

    record(
        "SUP-T05",
        "Temporary storage functional",
        valid,
        valid
    )

except OSError as error:
    record(
        "SUP-T05",
        "Temporary storage functional",
        False,
        error.strerror
    )

# Verify response handler registration.

handlers = [
    handler
    for handler in app.after_request_funcs.get(None, [])
    if handler.__name__ == "apply_security_headers"
]

record(
    "SUP-T06",
    "Single registered security response handler",
    len(handlers) == 1,
    len(handlers)
)

report = {
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "environment": "Synthetic PayBridge lab",
    "total_tests": len(results),
    "passed": sum(item["passed"] for item in results),
    "results": results
}

print(json.dumps(report, indent=2))
