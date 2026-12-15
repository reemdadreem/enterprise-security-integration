import json
import os
import urllib.request
import urllib.error
import urllib.parse
from datetime import datetime, timezone

BASE_URL = "http://paybridge-appsec-hardened:8080"

results = []


def send_request(path, identity=None):
    headers = {"Accept": "application/json"}

    if identity is not None:
        token = os.environ[
            f"EMPLOYEE_{identity}_TOKEN"
        ]
        headers["Authorization"] = "Bearer " + token

    request = urllib.request.Request(
        BASE_URL + path,
        headers=headers
    )

    try:
        response = urllib.request.urlopen(
            request,
            timeout=10
        )
    except urllib.error.HTTPError as error:
        response = error

    with response:
        raw = response.read().decode("utf-8")

        try:
            body = json.loads(raw)
        except json.JSONDecodeError:
            body = raw

        return {
            "status": response.status,
            "body": body,
            "headers": {
                key.lower(): value
                for key, value in response.headers.items()
            }
        }


def record(test_id, name, category, passed, observed):
    results.append({
        "test_id": test_id,
        "test": name,
        "category": category,
        "passed": bool(passed),
        "observed": observed
    })


home = send_request("/")

record(
    "HARD-T01",
    "Application availability",
    "functional",
    home["status"] == 200,
    home["status"]
)

health = send_request("/health")

record(
    "HARD-T02",
    "Application health",
    "functional",
    health["status"] == 200
    and health["body"] == {"status": "healthy"},
    health["body"]
)

query = urllib.parse.urlencode({
    "department": "Engineering"
})

search = send_request("/search?" + query, 1)

record(
    "HARD-T03",
    "Authenticated directory search",
    "functional",
    search["status"] == 200
    and isinstance(search["body"], list)
    and len(search["body"]) == 1
    and search["body"][0].get("department") == "Engineering"
    and "salary" not in search["body"][0],
    search["body"]
)

anonymous = send_request("/employees/1")

record(
    "HARD-T04",
    "Unauthenticated access denied",
    "security",
    anonymous["status"] == 401
    and anonymous["headers"].get(
        "www-authenticate"
    ) == "Bearer",
    anonymous["status"]
)

own = send_request("/employees/1", 1)

record(
    "HARD-T05",
    "Authorized employee access",
    "functional",
    own["status"] == 200
    and isinstance(own["body"], dict)
    and own["body"].get("id") == 1
    and own["body"].get("salary") == 95000,
    own["body"]
)

other = send_request("/employees/2", 1)

record(
    "HARD-T06",
    "Employee ownership enforced",
    "security",
    other["status"] == 403
    and isinstance(other["body"], dict)
    and "salary" not in other["body"],
    other["status"]
)

anonymous_search = send_request("/search?" + query)

record(
    "HARD-T07",
    "Search authentication enforced",
    "security",
    anonymous_search["status"] == 401,
    anonymous_search["status"]
)

missing = send_request("/nonexistent")

record(
    "HARD-T08",
    "Missing route handling",
    "functional",
    missing["status"] == 404,
    missing["status"]
)

required = {
    "x-content-type-options": "nosniff",
    "x-frame-options": "DENY",
    "referrer-policy": "no-referrer",
    "cache-control": "no-store"
}

responses = [
    home, health, search, anonymous,
    own, other, anonymous_search, missing
]

headers_valid = all(
    all(
        response["headers"].get(key) == value
        for key, value in required.items()
    )
    and "default-src 'none'" in response[
        "headers"
    ].get("content-security-policy", "")
    for response in responses
)

record(
    "HARD-T09",
    "Security headers across response types",
    "security",
    headers_valid,
    {
        "responses_checked": len(responses),
        "homepage_headers": home["headers"]
    }
)

server = home["headers"].get("server", "")

record(
    "HARD-T10",
    "Server version disclosure minimized",
    "security",
    "/" not in server
    and "werkzeug" not in server.lower()
    and "python" not in server.lower(),
    server
)

report = {
    "environment": "Isolated synthetic PayBridge lab",
    "target": BASE_URL,
    "timestamp": datetime.now(timezone.utc).isoformat(),
    "total_tests": len(results),
    "passed": sum(item["passed"] for item in results),
    "results": results
}

print(json.dumps(report, indent=2))
