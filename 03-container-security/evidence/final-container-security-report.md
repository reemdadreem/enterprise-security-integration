# CSE 301 - Container and Kubernetes Security Assessment

Author: Kareem Watts
Assessment date: 2026-12-13
Organization: PayBridge Solutions (simulated)
Assets: B003 and B004

## Executive Summary

The assessment evaluated an inherited Python payroll
application container and Kubernetes deployment configuration.

Remediation focused on attack surface reduction, least
privilege, runtime restrictions and preventive guardrails.

## Assessment Results

| Metric | Baseline | Hardened |
|---|---:|---:|
| Vulnerability findings | 492 | 58 |
| Critical findings | 5 | 0 |
| Unique CVEs | 273 | 17 |
| OS packages | 469 | 87 |
| Dockerfile failures | 2 | 0 |
| Kubernetes failures | 18 | 0 |
| Reported image disk usage | 1.64 GB | 196 MB |

Net vulnerability finding reduction: 88.21%.

## Implemented Container Controls

- Minimal Python base image.
- Updated application dependencies.
- Dedicated non-root execution identity.
- Gunicorn application server.
- Application health check.
- Read-only root filesystem.
- All Linux capabilities dropped.
- No-new-privileges restriction.
- CPU, memory and process limits.
- Controlled temporary writable storage.
- Localhost-only published port.

## Runtime and Functional Validation

- Runtime configuration checks:
  10/10 passed.
- Functional regression tests: 3/3 passed.
- Docker health status: healthy.
- Effective UID: 10001.
- Effective and bounding capabilities: zero.
- NoNewPrivs: 1.
- Seccomp filtering: active.
- Root filesystem write rejected.
- Temporary directory write succeeded.

## Targeted Vulnerability Verification

The following original findings were no longer detected
in the hardened HIGH/CRITICAL scan:

- CVE-2023-30861
- CVE-2023-25577
- CVE-2024-34069

## Kubernetes Configuration Assessment

The hardened manifests define:

- Dedicated namespace with Restricted Pod Security labels.
- Non-root security context.
- Privilege escalation and capability restrictions.
- Resource requests and limits.
- Readiness and liveness probes.
- Restricted service account token mounting.
- ClusterIP service.
- Ingress and egress network policy.
- Memory-backed temporary storage.

All 18 original failure IDs were no longer reported
after static configuration reassessment.

## Software Bill of Materials

Format: CycloneDX JSON.
Reported component entries: 116.

Evidence: evidence/hardened-sbom.json

## Residual Risk

Remaining findings: 58.
Reported fixes: 11.
No reported fixes: 47.

Further investigation and remediation are required.
See remediation/residual-risk-register.md.

## Limitations

- This is a local educational security assessment.
- Vulnerability scans focused on HIGH and CRITICAL findings.
- Finding reduction includes removed packages and updates.
- Zero detected critical findings does not mean zero risk.
- Functional tests cover three simple application endpoints.
- No production performance or load testing was performed.
- Kubernetes manifests were assessed statically.
- No live Kubernetes or AKS deployment was performed.
- Admission and network policy enforcement remain untested.
- Registry access and immutable image references are pending.
- Temporary volume permissions require cluster validation.
- Resource limits require production workload validation.
- Residual vulnerabilities have not been formally accepted.

## Evidence References

- scan-results/baseline-vulnerabilities.json
- scan-results/hardened-vulnerabilities.json
- scan-results/remediation-summary.json
- scan-results/baseline-config.json
- scan-results/hardened-config.json
- scan-results/kubernetes-remediation-summary.json
- evidence/runtime-validation.json
- evidence/hardened-process-security.txt
- evidence/hardened-runtime-inspect.json
- evidence/hardened-sbom.json

## Enterprise Recommendations

Use approved base images, immutable image references,
automated CI/CD security gates, registry scanning,
admission controls and continuous runtime monitoring.

Evaluate Azure Container Registry, AKS, Azure Policy
and Microsoft Defender for Containers as enterprise
implementation options.
