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
| CSE 201 - Vulnerability Management | Upcoming |
| CSE 301 - Container and Kubernetes Security | Upcoming |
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
