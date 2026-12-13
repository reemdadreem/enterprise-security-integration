# Container Residual Vulnerability Register

Assessment date: 2026-12-13
Asset: B003 - PayBridge Payroll Container
Status: Open - Further investigation required

- Remaining findings: 58
- Findings with reported fixes: 11
- Findings without reported fixes: 47
- Proposed owner: Application Engineering
- Proposed oversight: Cloud Security Engineering
- Risk acceptance: Not requested or approved

## Findings with reported fixes

| CVE | Package | Installed | Reported fix |
|---|---|---|---|
| CVE-2026-136270 | libc-bin | 2.41-12+deb13u5 | 2.41-12+deb13u6 |
| CVE-2026-136270 | libc6 | 2.41-12+deb13u5 | 2.41-12+deb13u6 |
| CVE-2026-107494 | libssl3t64 | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |
| CVE-2026-124709 | libssl3t64 | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |
| CVE-2026-124851 | libzstd1 | 1.5.7+dfsg-1 | 1.5.7+dfsg-1+deb13u1 |
| CVE-2026-107494 | openssl | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |
| CVE-2026-124709 | openssl | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |
| CVE-2026-107494 | openssl-provider-legacy | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |
| CVE-2026-124709 | openssl-provider-legacy | 3.5.9-1~deb13u1 | 3.5.10-1~deb13u1 |
| CVE-2026-23949 | jaraco.context | 5.3.0 | 6.1.0 |
| CVE-2026-24049 | wheel | 0.45.1 | 0.46.2 |

## Findings without reported fixes

| CVE | Package | Installed | Severity |
|---|---|---|---|
| CVE-2026-76642 | bsdutils | 1:2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78408 | bsdutils | 1:2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78409 | bsdutils | 1:2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78410 | bsdutils | 1:2.41.5-0+deb13u1 | HIGH |
| CVE-2026-54369 | libacl1 | 2.3.2-2+b1 | HIGH |
| CVE-2026-76642 | libblkid1 | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78408 | libblkid1 | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78409 | libblkid1 | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78410 | libblkid1 | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-76642 | liblastlog2-2 | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78408 | liblastlog2-2 | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78409 | liblastlog2-2 | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78410 | liblastlog2-2 | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-76642 | libmount1 | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78408 | libmount1 | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78409 | libmount1 | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78410 | libmount1 | 2.41.5-0+deb13u1 | HIGH |
| CVE-2025-69720 | libncursesw6 | 6.5+20250216-2 | HIGH |
| CVE-2026-76642 | libsmartcols1 | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78408 | libsmartcols1 | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78409 | libsmartcols1 | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78410 | libsmartcols1 | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-119373 | libsqlite3-0 | 3.46.1-7+deb13u2 | HIGH |
| CVE-2026-119374 | libsqlite3-0 | 3.46.1-7+deb13u2 | HIGH |
| CVE-2026-119379 | libsqlite3-0 | 3.46.1-7+deb13u2 | HIGH |
| CVE-2026-16742 | libsystemd0 | 257.13-1~deb13u1 | HIGH |
| CVE-2025-69720 | libtinfo6 | 6.5+20250216-2 | HIGH |
| CVE-2026-16742 | libudev1 | 257.13-1~deb13u1 | HIGH |
| CVE-2026-76642 | libuuid1 | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78408 | libuuid1 | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78409 | libuuid1 | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78410 | libuuid1 | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-76642 | login | 1:4.16.0-2+really2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78408 | login | 1:4.16.0-2+really2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78409 | login | 1:4.16.0-2+really2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78410 | login | 1:4.16.0-2+really2.41.5-0+deb13u1 | HIGH |
| CVE-2026-76642 | mount | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78408 | mount | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78409 | mount | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78410 | mount | 2.41.5-0+deb13u1 | HIGH |
| CVE-2025-69720 | ncurses-base | 6.5+20250216-2 | HIGH |
| CVE-2025-69720 | ncurses-bin | 6.5+20250216-2 | HIGH |
| CVE-2026-9538 | perl-base | 5.40.1-6+deb13u1 | HIGH |
| CVE-2026-76642 | util-linux | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78408 | util-linux | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78409 | util-linux | 2.41.5-0+deb13u1 | HIGH |
| CVE-2026-78410 | util-linux | 2.41.5-0+deb13u1 | HIGH |

## Recommended next actions

1. Validate affected versions against vendor advisories.
2. Investigate runtime applicability and exploitability.
3. Evaluate available package updates and removal options.
4. Rebuild, rescan and repeat functional tests.
5. Monitor findings without reported fixes.
6. Establish remediation owners and risk-based deadlines.

Existing hardening controls reduce exposure but do not automatically resolve remaining CVEs.

A missing scanner-reported fix does not establish that no vendor fix or alternative mitigation exists.
