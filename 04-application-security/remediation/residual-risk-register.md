# PayBridge Application Security Residual Risk Register

Assessment date: December 15, 2026

Environment: Synthetic post-acquisition security lab

## APP-R001

- CVE: CVE-2026-23949
- Component: jaraco.context
- Installed version: 5.3.0
- Scanner-reported fixed version: 6.1.0
- Severity: HIGH
- Status: OPEN
- Location: setuptools/_vendor
- Runtime applicability: Not independently established
- Proposed owner: Application Engineering
- Oversight: Cloud Security

### Recommended remediation

Investigate a supported setuptools release containing
the corrected vendored dependency.

Alternatively, evaluate removing unnecessary packaging
tooling from the final runtime image.

Rebuild, rescan and repeat application regression tests.

## APP-R002

- CVE: CVE-2026-24049
- Component: wheel
- Installed version: 0.45.1
- Scanner-reported fixed version: 0.46.2
- Severity: HIGH
- Status: OPEN
- Location: setuptools/_vendor
- Runtime applicability: Not independently established
- Proposed owner: Application Engineering
- Oversight: Cloud Security

### Recommended remediation

Investigate the parent setuptools package and its
vendored wheel dependency.

Verify the corrected component in the resulting image
rather than relying only on top-level pip output.

Rebuild, rescan and repeat application regression tests.

## Existing defensive controls

- Non-root application process
- Read-only root filesystem
- Dropped Linux capabilities
- No-new-privileges enforcement
- Internal Docker network
- No published application ports
- CPU, memory and process limits

These controls reduce portions of the runtime attack
surface but do not establish that the remaining
vulnerabilities are unexploitable.

## Release disposition

BLOCK under the current demonstration release policy.

No risk exception has been approved.

A production exception would require documented
applicability analysis, business justification,
compensating controls, accountable ownership,
expiration and authorized approval.

## Follow-up

Refresh vulnerability intelligence before reassessment.

Proposed review cadence: weekly until remediation.

No production deployment is authorized by this report.
