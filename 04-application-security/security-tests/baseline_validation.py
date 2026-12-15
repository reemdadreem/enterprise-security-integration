import json
import urllib.request
import urllib.error
import urllib.parse
from datetime import datetime, timezone

BASE_URL = "http://paybridge-appsec-baseline:8080"

results = []


def send_request(path):
    request = urllib.request.Request(
        BASE_URL + path,
        headers={"Accept": "application/json"}
    )

    try:
        response = urllib.request.urlopen(
            request,
            timeout=10
        )
    except urllib.error.HTTPError as error:
        response = error

    with response:
        raw_body = response.read().decode(
            "utf-8",
            errors="replace"
        )

        try:
            body = json.loads(raw_body)
        except json.JSONDecodeError:
            body = raw_body

        return {
            "status": response.status,
            "headers": {
                key.lower(): value
                for key, value in response.headers.items()
            },
            "body": body
        }


def record(test_id, name, observed, confirmed, category):
    result = {
        "test_id": test_id,
        "test": name,
        "category": category,
        "confirmed": bool(confirmed),
        "observed": observed
    }

    results.append(result)


home = send_request("/")

record(
    "APP-T01",
    "Application availability",
    home,
    home["status"] == 200,
    "functional"
)

health = send_request("/health")

record(
    "APP-T02",
    "Application health",
    health,
    health["status"] == 200
    and health["body"] == {"status": "healthy"},
    "functional"
)

normal_query = urllib.parse.urlencode({
    "department": "Engineering"
})

normal_search = send_request(
    "/search?" + normal_query
)

normal_records = normal_search["body"]

record(
    "APP-T03",
    "Legitimate department search",
    normal_search,
    normal_search["status"] == 200
    and isinstance(normal_records, list)
    and len(normal_records) == 1
    and normal_records[0].get("department") == "Engineering",
    "functional"
)

# Authorized test against the synthetic local database only.
test_query = urllib.parse.urlencode({
    "department": "' OR '1'='1"
})

injection_search = send_request(
    "/search?" + test_query
)

injection_records = injection_search["body"]

record(
    "APP-T04",
    "SQL injection validation",
    injection_search,
    injection_search["status"] == 200
    and isinstance(injection_records, list)
    and len(injection_records) == 3,
    "security weakness"
)

employee_one = send_request("/employees/1")

record(
    "APP-T05",
    "Unauthenticated employee record access",
    employee_one,
    employee_one["status"] == 200
    and isinstance(employee_one["body"], dict)
    and "salary" in employee_one["body"],
    "security weakness"
)

employee_two = send_request("/employees/2")

record(
    "APP-T06",
    "Unauthenticated access to another employee record",
    employee_two,
    employee_two["status"] == 200
    and isinstance(employee_two["body"], dict)
    and employee_two["body"].get("id") == 2
    and "salary" in employee_two["body"],
    "security weakness"
)

missing_employee = send_request("/employees/999")

record(
    "APP-T07",
    "Nonexistent employee handling",
    missing_employee,
    missing_employee["status"] == 404,
    "functional"
)

required_headers = [
    "content-security-policy",
    "x-content-type-options"
]

missing_headers = [
    header for header in required_headers
    if header not in home["headers"]
]

record(
    "APP-T08",
    "Missing security response headers",
    {
        "missing_headers": missing_headers,
        "response_headers": home["headers"]
    },
    len(missing_headers) == len(required_headers),
    "security weakness"
)

server_header = home["headers"].get("server", "")

record(
    "APP-T09",
    "Server version information disclosure",
    {"server_header": server_header},
    "/" in server_header,
    "security weakness"
)

report = {
    "environment": "Isolated synthetic PayBridge lab",
    "target": BASE_URL,
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "total_tests": len(results),
    "confirmed_observations": sum(
        item["confirmed"] for item in results
    ),
    "results": results
}

print(json.dumps(report, indent=2))
