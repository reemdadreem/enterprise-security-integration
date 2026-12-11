# Enterprise Cloud Security Baseline

## Objective

Establish consistent security requirements across
newly acquired cloud environments.

## Scope

- Company A: PeopleCore HR
- Company B: PayBridge Solutions

## Reference Frameworks

- CIS Microsoft Azure Foundations Benchmark
- Microsoft Cloud Security Benchmark (MCSB)
- NIST SP 800-53

## Security Requirements

| ID | Domain | Security Requirement |
|---|---|---|
| SEC-001 | Network | Prohibit unrestricted SSH access |
| SEC-002 | Network | Prohibit unrestricted RDP access |
| SEC-003 | Storage | Disable unnecessary public network access |
| SEC-004 | Storage | Prohibit anonymous blob access |
| SEC-005 | Encryption | Enforce secure transfer |
| SEC-006 | Identity | Enforce least privilege |
| SEC-007 | Key Vault | Restrict public network access |
| SEC-008 | Monitoring | Enable security-relevant logging |
| SEC-009 | Compute | Require approved and hardened VM images |
| SEC-010 | Compute | Maintain operating system patch compliance |

## Enforcement Strategy

- Terraform: Secure infrastructure configuration
- Azure Policy: Preventive and detective guardrails
- Checkov: Infrastructure-as-code assessment
- Defender for Cloud: Continuous posture assessment
- Azure Update Manager: VM patch management

## Remediation Workflow

1. Discover
2. Investigate
3. Validate
4. Remediate
5. Verify
6. Prevent