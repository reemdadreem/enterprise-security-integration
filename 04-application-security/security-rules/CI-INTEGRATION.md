# Application Security CI Integration

## Purpose

Evaluate application security evidence against
a version-controlled release policy.

## Workflow

.github/workflows/application-security.yml

## Triggers

- Relevant pushes to main
- Relevant pull requests
- Manual workflow execution

## Security controls

- Read-only repository permissions
- No persistent checkout credentials
- Five-minute execution timeout
- Version-controlled release thresholds
- Security decision retained as a workflow artifact

## Current expected result

BLOCK

The hardened application has two remaining HIGH
dependency findings associated with components
vendored inside setuptools.

All other evaluated hardened controls pass.

## Current implementation scope

This workflow evaluates existing assessment evidence.
It does not generate fresh SAST, SCA or DAST reports.

The security gate has been executed locally.
Hosted GitHub Actions execution remains to be verified.

## Production requirements

- Generate fresh assessments for each candidate build.
- Associate evidence with the commit and image digest.
- Validate report integrity and freshness.
- Verify expected scan targets and test coverage.
- Pin third-party actions to reviewed commit SHAs.
- Protect security policy and workflow changes.
- Configure required status checks and branch protection.
- Implement formally approved, time-limited exceptions.
- Require independent remediation verification.

A successful evidence gate alone does not establish
production readiness or comprehensive security coverage.
