# PayBridge Application Security and DevSecOps

## CSE 401 - Final Assessment Report

Assessment date: December 15, 2026

## 1. Executive Summary

A synthetic payroll application was assessed as part
of an enterprise post-acquisition security integration
capstone.

The assessment covered source code, software
dependencies, running application behavior,
container runtime controls and automated release
policy evaluation.

The hardened candidate achieved substantial
improvements while preserving tested application
functionality.

Production release remains blocked because two
HIGH dependency findings remain unresolved.

## 2. Assessment Results

| Assessment | Baseline | Hardened | Reduction |
|---|---:|---:|---:|
| SAST findings | 2 | 0 | 100% |
| SCA findings | 5 | 2 | 60% |
| DAST alert groups | 3 | 0 | 100% |

These measurements represent scanner observations
within the selected assessment scopes.

They are not necessarily unique vulnerabilities.

## 3. Application Remediation

Implemented controls:

- Parameterized SQL queries
- Demonstration bearer-token authentication
- Employee record ownership enforcement
- Authenticated directory search
- Removal of salary information from search results
- Removal of an unused synthetic hardcoded secret
- Updated Flask and Werkzeug dependencies
- Gunicorn application server
- Content Security Policy
- X-Content-Type-Options
- X-Frame-Options
- Referrer-Policy
- Cache-Control

## 4. Container Runtime Hardening

- Non-root UID and GID 10001
- Read-only root filesystem
- Restricted temporary filesystem
- All Linux capabilities dropped
- No-new-privileges enabled
- Internal Docker network
- No published application ports
- Resource limits
- Application health check

## 5. Independent Validation

Regression checks: 10 of 10 passed.

Supplemental checks: 6 of 6 passed.

Total: 16 of 16 passed.

Validation demonstrated:

- Application availability
- Application health
- Authorized employee record access
- Rejection of unauthenticated requests
- Rejection of invalid demonstration credentials
- Employee ownership enforcement
- Security response headers
- SQL parameter binding in source
- Read-only filesystem enforcement
- Functional temporary storage

## 6. DevSecOps Release Gate

A version-controlled JSON release policy and Python
evaluator were implemented.

The policy requires:

- Zero SAST findings
- Zero HIGH and CRITICAL dependency findings
- Zero DAST alert groups
- All required validation checks passing

Baseline decision: BLOCK.

Hardened decision: BLOCK.

Five of six hardened controls passed.

The remaining blocker is the presence of two HIGH
dependency findings.

The gate was executed and verified locally.

A GitHub Actions evidence-evaluation workflow was
created. Hosted execution remains unverified.

## 7. Residual Risk

Two HIGH dependency findings remain in components
vendored inside setuptools:

- CVE-2026-23949: jaraco.context
- CVE-2026-24049: wheel

See remediation/residual-risk-register.md.

No formal risk acceptance or exception exists.

## 8. Evidence Inventory

### Source and dependency assessments

- scan-results/semgrep-baseline.json
- scan-results/semgrep-hardened.json
- scan-results/sca-baseline.json
- scan-results/sca-hardened.json
- scan-results/appsec-comparative-summary.json

### Dynamic application assessments

- scan-results/zap-baseline.json
- scan-results/zap-baseline.html
- scan-results/zap-hardened.json
- scan-results/zap-hardened.html
- scan-results/appsec-dast-summary.json

### Validation evidence

- evidence/baseline-security-validation.json
- evidence/hardened-security-validation.json
- evidence/supplemental-security-validation.json
- evidence/appsec-hardened-runtime-inspect.json
- evidence/appsec-hardened-process-security.txt

### DevSecOps evidence

- security-rules/release-policy.json
- security-rules/security_gate.py
- security-rules/CI-INTEGRATION.md
- evidence/security-gate-baseline.json
- evidence/security-gate-hardened.json
- evidence/appsec-final-scorecard.json

## 9. Assessment Limitations

- Synthetic employee data and simulated business
  authorization requirements.
- Local Docker environment, not production cloud.
- Demonstration bearer tokens, not enterprise
  identity federation or production authentication.
- Internal HTTP without production TLS.
- SAST covered one Python source file.
- Semgrep executed 151 rules, but registry rule
  definitions were not independently version-pinned.
- SCA was limited to HIGH and CRITICAL library
  findings, not comprehensive operating-system risk.
- Trivy database metadata matched across assessments,
  but the cached database was past its update time.
- ZAP performed limited passive scanning across
  three discovered URLs.
- No comprehensive authenticated DAST assessment.
- SQL parameter binding was verified in source;
  comprehensive injection testing was not performed.
- Invalid credential validation used the Flask
  test client rather than the network interface.
- CI workflow evaluates existing evidence rather
  than generating fresh build-specific assessments.
- Hosted workflow execution and branch protection
  have not been verified.
- Runtime applicability of remaining dependency
  findings has not been independently established.

## 10. Final Disposition

The application security assessment and remediation
exercise is complete within the documented lab scope.

The hardened candidate demonstrates measurable
security improvements and successful validation.

The release gate correctly remains BLOCKED.

Production release would require residual risk
remediation or authorized exceptions, refreshed
assessments and additional deployment validation.
