# MaxSecure — Security Control Implementation Tracker

| Control | Technology | Deployment | Validation |
|---|---|---|---|
| C01 | TLS | Pending | Pending |
| C02 | Secure cookies | Pending | Pending |
| C03 | Authentication rate limiting | Pending | Pending |
| C04 | SSH hardening | Partial | Pending |
| C05 | UFW firewall | Pending | Pending |
| C06 | PostgreSQL least privilege | Partial | Pending |
| C07 | AIDE | Pending | Pending |
| C08 | Auditd | Pending | Pending |
| C09 | AppArmor application confinement | Pending | Pending |
| C10 | Systemd sandboxing | Pending | Pending |
| C11 | HTTP security headers | Pending | Pending |
| C12 | Snort IDS | Pending | Pending |
| C13 | Snort IPS | Pending | Pending |
| C14 | Fail2ban | Pending | Pending |
| C15 | Centralized logging | Pending | Pending |
| C16 | Log rotation and retention policy | Pending verification | Pending |
| C17 | Gitleaks | Pending | Pending |
| C18 | Vulnerability scanning | Pending | Pending |
| C19 | Independent encrypted backups | Pending | Pending |
| C20 | Resource and request limits | Partial | Pending |
| C21 | Kernel hardening | Pending | Pending |
| C22 | Automated authorization tests | Pending | Pending |
| C23 | CI/CD security | Pending | Pending |
| C24 | Trusted reverse proxy | Implemented | Pending formal validation |
| C25 | SSH key management | Partial | Pending |
| C26 | Security update policy | Pending verification | Pending |
| C27 | Repository protection | Pending verification | Pending |
| C28 | Time synchronization | Pending verification | Pending |

## Status Definitions

- Pending: control has not yet been implemented.
- Pending verification: current configuration requires inspection.
- Partial: some security measures are already present.
- Implemented: control has been configured.
- Validated: control effectiveness has been demonstrated through testing.

## Completion Criteria

Every implemented control must be associated with configuration evidence, test results and updated risk assessment information.
