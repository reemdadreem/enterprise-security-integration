# PeopleCore HR - Cloud Security Assessment

Assessment Date: December 11, 2026
Project: Enterprise Post-Acquisition Security Integration
Environment: Simulated Azure Production Environment
Assessment Type: Infrastructure-as-Code Security Assessment

## 1. Executive Summary

A security assessment was performed against inherited
Azure infrastructure using Terraform and Checkov.

The assessment identified weaknesses in network security,
storage access, encryption, identity, data protection,
and security monitoring configurations.

Security controls were implemented through Terraform
and reassessed using automated security scanning
and Terraform mock tests.

## 2. Assessment Results

| Metric | Initial | Final |
|---|---:|---:|
| Passed Checks | 11 | 40 |
| Failed Checks | 18 | 1 |
| Total Evaluated Checks | 29 | 41 |
| Pass Rate | 37.9% | 97.6% |

Original failed checks resolved: 17 of 18
Pass rate improvement: 59.7 percentage points

Additional resources introduced additional security checks.

## 3. Security Controls Implemented

- Restricted SSH and RDP access
- Network segmentation and subnet-specific NSGs
- Disabled public storage network access
- Disabled anonymous blob access
- Enforced HTTPS and minimum TLS requirements
- Configured private endpoints and private DNS
- Disabled storage Shared Key authorization
- Configured SAS expiration monitoring
- Configured storage soft delete and replication
- Configured Key Vault RBAC and purge protection
- Configured customer-managed encryption keys
- Configured HSM-backed keys and key rotation
- Configured centralized diagnostic logging
- Defined preventive Azure Policy guardrails

## 4. Validation Results

Terraform configuration validation: PASSED
Terraform mock tests: 3 PASSED, 0 FAILED
Checkov parsing errors: 0

Mock tests validated storage security, Key Vault
security, and policy assignment configuration.

## 5. Outstanding Findings and Limitations

### CKV_AZURE_33 - Storage Queue Logging

The scanner evaluates a deprecated nested Terraform
configuration and does not recognize the implemented
Azure Monitor diagnostic settings.

Scanner coverage limitation documented.
Runtime logging verification remains outstanding.
Exception approval has not been obtained.

### Provider Deprecation Warning

The AzureRM provider has deprecated key_name in
favor of key_vault_key_id for the customer-managed
key association.

Migration and regression testing are required
before upgrading to AzureRM v5.0.

### Deployment Limitations

Infrastructure was validated locally using Terraform,
Checkov, and mocked provider tests.

No live Azure deployment was performed.

Runtime connectivity, identity authorization,
diagnostic log ingestion, application health,
and Azure Policy enforcement remain unverified.

## 6. Recommended Next Steps

- Validate controls in an authorized Azure environment.
- Test private DNS resolution and application connectivity.
- Confirm encryption key access and rotation behavior.
- Verify centralized security log ingestion.
- Test policy enforcement with compliant and
  noncompliant deployment requests.
- Establish continuous posture monitoring.
- Resolve or formally review outstanding findings.

## 7. Conclusion

The inherited infrastructure configuration demonstrated
measurable improvement against the evaluated
security checks.

Local assessment and remediation activities are complete.
Production readiness remains subject to deployment,
runtime validation, and formal security approval.
