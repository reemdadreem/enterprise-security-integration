import json
import argparse
from pathlib import Path
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent.parent

parser = argparse.ArgumentParser(
    description="Evaluate application security evidence"
)

parser.add_argument(
    "--profile",
    choices=["baseline", "hardened"],
    required=True
)

args = parser.parse_args()

profile = args.profile


def load(relative_path):
    path = ROOT / relative_path

    if not path.is_file():
        raise ValueError(
            f"Required evidence missing: {relative_path}"
        )

    return json.loads(path.read_text())


policy = load(
    "security-rules/release-policy.json"
)

thresholds = policy["thresholds"]

checks = []


def evaluate(name, observed, maximum):
    checks.append({
        "control": name,
        "observed": observed,
        "maximum_allowed": maximum,
        "passed": observed <= maximum
    })


# SAST assessment

sast = load(
    f"scan-results/semgrep-{profile}.json"
)

if "results" not in sast or sast.get("errors"):
    raise ValueError("Invalid SAST assessment")

evaluate(
    "SAST findings",
    len(sast["results"]),
    thresholds["sast_findings"]
)


# SCA assessment

sca = load(
    f"scan-results/sca-{profile}.json"
)

if not sca.get("Results"):
    raise ValueError("Missing SCA assessment targets")

vulnerabilities = [
    item
    for target in sca["Results"]
    for item in (target.get("Vulnerabilities") or [])
]

for severity in ("CRITICAL", "HIGH"):
    count = sum(
        item.get("Severity") == severity
        for item in vulnerabilities
    )

    evaluate(
        f"SCA {severity}",
        count,
        thresholds[f"sca_{severity.lower()}"]
    )


# DAST assessment

dast = load(
    f"scan-results/zap-{profile}.json"
)

if not dast.get("site"):
    raise ValueError("Missing DAST assessment sites")

alerts = [
    alert
    for site in dast["site"]
    for alert in site.get("alerts", [])
]

evaluate(
    "DAST alert groups",
    len(alerts),
    thresholds["dast_alert_groups"]
)


# Hardened application validation

if policy["require_all_validation_tests"]:

    if profile == "hardened":

        reports = [
            "evidence/hardened-security-validation.json",
            "evidence/supplemental-security-validation.json"
        ]

        for filename in reports:

            report = load(filename)
            results = report.get("results", [])

            if not results:
                raise ValueError(
                    f"No validation results: {filename}"
                )

            if len(results) != report.get("total_tests"):
                raise ValueError(
                    f"Inconsistent test count: {filename}"
                )

            failures = sum(
                item.get("passed") is not True
                for item in results
            )

            evaluate(
                Path(filename).stem,
                failures,
                0
            )

    else:
        checks.append({
            "control": "Hardened validation evidence",
            "observed": "Not available for baseline",
            "maximum_allowed": 0,
            "passed": False
        })


# Final policy decision

passed = all(
    check["passed"] for check in checks
)

report = {
    "policy": policy["policy_name"],
    "policy_version": policy["version"],
    "profile": profile,
    "timestamp": datetime.now(
        timezone.utc
    ).isoformat(),
    "decision": "PASS" if passed else "BLOCK",
    "total_controls": len(checks),
    "passed_controls": sum(
        check["passed"] for check in checks
    ),
    "checks": checks
}

output = (
    ROOT / "evidence"
    / f"security-gate-{profile}.json"
)

output.write_text(
    json.dumps(report, indent=2) + "\n"
)

print("\n=== SECURITY GATE RESULTS ===")
print("Profile:", profile)

for check in checks:
    status = "PASS" if check["passed"] else "BLOCK"

    print(
        status,
        "-",
        check["control"],
        "- Observed:",
        check["observed"]
    )

print("\nDecision:", report["decision"])
print("Evidence:", output.name)

raise SystemExit(0 if passed else 1)
