# Enterprise Post-Acquisition Security Integration

## Project Overview

A simulated enterprise security engineering project
focused on securing inherited cloud infrastructure
and applications following corporate acquisitions.

## Acquired Companies

- PeopleCore HR: Azure cloud infrastructure
- PayBridge Solutions: Payroll application workloads

## Project Milestones

| Milestone | Status |
|---|---|
| CSE 101 - Cloud Security Engineering | Local lab complete |
| CSE 201 - Vulnerability Management | Completed (Local Assessment) |
| CSE 301 - Container and Kubernetes Security | Completed (Local Assessment) |
| CSE 401 - Application Security | Upcoming |

## PeopleCore Security Assessment Results

| Metric | Before | After |
|---|---:|---:|
| Passed Checks | 11 | 40 |
| Failed Checks | 18 | 1 |
| Checkov Pass Rate | 37.9% | 97.6% |

- Pass rate improvement: 59.7 percentage points
- Original failed checks resolved: 17 of 18
- Terraform mock tests: 3 passed, 0 failed
- Final scanner parsing errors: 0

## Engineering Methodology

Discover -> Assess -> Investigate -> Remediate
-> Verify -> Prevent -> Document

## Technology Stack

- Terraform
- Checkov
- Azure security configurations
- Azure Policy
- Git

Planned: Python, Trivy, Docker, Kubernetes,
application security scanning and DevSecOps.

## Security Frameworks

- CIS Azure Foundations Benchmark
- Microsoft Cloud Security Benchmark
- NIST SP 800-53

## Supporting Evidence

[Final Assessment Report](01-cloud-hardening/evidence/final-assessment-report.md)

[Security Baseline](documentation/security-baseline.md)

[Scanner Investigation](01-cloud-hardening/evidence/CKV_AZURE_33-investigation.md)

## Limitations

This is an independent educational project.
Infrastructure was validated locally using Terraform,
Checkov and mocked provider tests.

No live Azure deployment was performed.
Runtime verification and formal exception approval
remain outstanding.

## Author

Kareem Watts


## CSE 201 - Vulnerability Management

### PayBridge Solutions Assessment

An inherited NGINX container image was assessed
using Trivy and Python automation.

A replacement image was evaluated and compared
against the original vulnerability baseline.

| Security Metric | Before | After |
|---|---:|---:|
| Total findings | 236 | 68 |
| Critical findings | 21 | 1 |
| High findings | 215 | 67 |
| Unique CVEs | 146 | 29 |

### Assessment Outcomes

- 71.19% overall finding reduction
- 95.24% critical finding reduction
- 168 net reduction in detected findings
- Automated CSV and JSON reporting
- Emergency CVE applicability assessment
- Residual risk documentation
- Container image digest traceability

### Tools

- Trivy
- Python
- Docker Hub
- Git and GitHub

### Project Evidence

[Final Vulnerability Report](02-vulnerability-management/vulnerability-reports/final-vulnerability-report.md)

[Python Automation](automation/scripts/vulnerability_analysis.py)

[Residual Risk Register](02-vulnerability-management/remediation/residual-risk-register.md)

[Remediation Summary](02-vulnerability-management/vulnerability-reports/remediation-summary.json)

[Emergency CVE Assessment](02-vulnerability-management/vulnerability-reports/emergency-cve-assessment.json)

### Assessment Limitations

Remote container image assessments were performed.
Production deployment, application compatibility
testing and runtime exploitability validation
remain outstanding.

## CSE 301 - Container and Kubernetes Security

### Objective

Assess and harden an inherited PayBridge payroll
application container and Kubernetes configuration
as part of a simulated post-acquisition integration.

### Assessment Results

| Metric | Baseline | Hardened |
|---|---:|---:|
| Vulnerability findings | 492 | 58 |
| Critical findings | 5 | 0 |
| High findings | 487 | 58 |
| Unique CVEs | 273 | 17 |
| OS packages | 469 | 87 |
| Dockerfile failures | 2 | 0 |
| Kubernetes configuration failures | 18 | 0 |
| Reported image disk usage | 1.64 GB | 196 MB |

### Validation Results

- Vulnerability finding reduction: 88.21%.
- Runtime configuration checks: 10/10 passed.
- Functional regression tests: 3/3 passed.
- Docker health status: healthy.
- Non-root execution independently verified.
- Effective and bounding capabilities: zero.
- Read-only filesystem enforcement verified.
- Three targeted CVEs no longer detected.
- CycloneDX SBOM: 116 component entries.

### Security Controls

- Minimal base image and updated dependencies.
- Dedicated non-root execution identity.
- Capability and privilege escalation restrictions.
- Read-only root filesystem.
- Resource limits and health monitoring.
- Kubernetes Restricted Pod Security configuration.
- Service account token restrictions.
- Kubernetes network segmentation.

### Tools

Docker, Trivy, Python, Kubernetes YAML,
CycloneDX and Git.

The reusable Python vulnerability analysis automation
developed during CSE 201 was successfully reused
for container vulnerability reporting.

### Residual Risk

58 high-severity findings remain open.

- 11 findings with scanner-reported fixes.
- 47 findings without scanner-reported fixes.

Further applicability assessment, vendor validation
and remediation are required.

### Evidence

- [Final Container Security Report](03-container-security/evidence/final-container-security-report.md)
- [Residual Risk Register](03-container-security/remediation/residual-risk-register.md)
- [Vulnerability Comparison](03-container-security/scan-results/remediation-summary.json)
- [Kubernetes Comparison](03-container-security/scan-results/kubernetes-remediation-summary.json)
- [Runtime Validation](03-container-security/evidence/runtime-validation.json)
- [Software Bill of Materials](03-container-security/evidence/hardened-sbom.json)

### Limitations

Docker runtime controls were tested locally.

Kubernetes manifests were assessed statically.
No live AKS deployment, admission enforcement
or network policy enforcement was tested.

Residual vulnerabilities remain open and have
not been formally accepted.

<!-- FINAL-CAPSTONE-SCORECARD-START -->

## Final Enterprise Security Capstone Results

Completed: December 15, 2026

### Comparative Assessment Scorecard

| Security Discipline | Baseline | Hardened | Improvement |
|---|---:|---:|---:|
| Cloud infrastructure control pass rate | 37.9% | 97.6% | +59.7 percentage points |
| Vulnerability management findings | 236 | 68 | 71.2% reduction |
| Container vulnerability findings | 492 | 58 | 88.2% reduction |
| Critical container findings | 5 | 0 | 100% reduction |
| Kubernetes configuration findings | 18 | 0 | 100% reduction |
| Application SAST findings | 2 | 0 | 100% reduction |
| Application SCA findings | 5 | 2 | 60% reduction |
| Application DAST alert groups | 3 | 0 | 100% reduction |

### Application Security and DevSecOps

- 10 of 10 regression checks passed.
- 6 of 6 supplemental validation checks passed.
- Automated release policy implemented in Python.
- GitHub Actions evidence-gate workflow prepared.
- Hardened release decision: BLOCK.
- Two HIGH dependency findings remain open.

### Application Security Evidence

- [Application Security Source and Artifacts](04-application-security/)
- [Final Application Security Report](04-application-security/evidence/final-application-security-report.md)
- [Application Security Scorecard](04-application-security/evidence/appsec-final-scorecard.json)
- [Residual Risk Register](04-application-security/remediation/residual-risk-register.md)
- [Release Security Policy](04-application-security/security-rules/release-policy.json)
- [Security Gate Evaluator](04-application-security/security-rules/security_gate.py)
- [CI Integration Documentation](04-application-security/security-rules/CI-INTEGRATION.md)

### Assessment Scope and Limitations

This portfolio represents a synthetic enterprise
post-acquisition security integration exercise.

The project includes locally executed assessments,
Docker runtime validation, static infrastructure
and Kubernetes assessments, and Terraform mock tests.

No production Azure environment or live Kubernetes
cluster was deployed.

Scanner findings represent the selected assessment
scopes and are not necessarily unique vulnerabilities.

Residual risks remain documented and open.

The application release gate was verified locally.
Hosted GitHub Actions execution remains unverified.

The workflow evaluates existing evidence rather than
generating fresh assessments for every build.

Completion of the capstone does not constitute
production release authorization.

<!-- FINAL-CAPSTONE-SCORECARD-END -->
