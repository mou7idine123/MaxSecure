# MaxSecure — Baseline Security Findings

## Assessment Summary

- Environment: Ubuntu Server 24.04 LTS
- Infrastructure: Multipass virtual machine
- Resources: 2 vCPUs, 2 GB RAM, 25 GB storage
- Assessment type: Pre-hardening security audit
- Assessment date: December 2026

## Security Findings Register

| ID | Finding | Severity | Remediation phase | Status |
|---|---|---|---|---|
| F001 | Unencrypted HTTP communication | High | 10 | Open |
| F002 | UFW firewall inactive | High | 07 | Open |
| F003 | Systemd exposure score of 9.2 | High | 05 | Open |
| F004 | Direct root SSH key authentication permitted | Medium | 06 | Open |
| F005 | Application database ownership privileges | High | 09 | Verification required |
| F006 | Missing X-Frame-Options header | Medium | 10 | Open |
| F007 | Missing Content-Security-Policy header | Medium | 10 | Open |
| F008 | Missing X-Content-Type-Options header | Low | 10 | Open |
| F009 | Nginx version disclosure | Low | 10 | Open |
| F010 | Missing dedicated application confinement | High | 05 | Open |
| F011 | Missing authentication rate limiting | Medium | 11 | Open |
| F012 | Missing network intrusion detection | Medium | 14 | Open |
| F013 | Missing network intrusion prevention | Medium | 15 | Open |
| F014 | Missing dedicated file integrity monitoring | Medium | 12 | Open |
| F015 | Insufficient independent security log protection | Medium | 17 | Open |

## Positive Security Results

| Control | Assessment result |
|---|---|
| TCP network exposure | Only ports 22 and 80 observed open |
| PostgreSQL network isolation | Passed |
| Gunicorn network isolation | Passed |
| Sensitive file permissions | 9 of 9 inspected paths acceptable |
| Bandit SAST | Zero findings across 480 lines of Python |
| pip-audit SCA | Zero known vulnerabilities reported |
| Gitleaks | Zero secrets reported |
| Dedicated application account | Implemented |
| Application authentication | Implemented |
| Role-based access control | Implemented |

## Remediation Strategy

1. Linux operating system and service hardening.
2. SSH security and authentication protection.
3. Firewall and network security.
4. Kernel security configuration.
5. PostgreSQL privilege separation.
6. Nginx and TLS hardening.
7. Application security improvements.
8. Host and network intrusion detection.
9. Security monitoring and automation.

## Assessment Limitations

Finding severity classifications are preliminary qualitative estimates.

Missing defensive controls and elevated configuration exposure scores do not necessarily represent exploitable vulnerabilities.

Automated scanners cannot guarantee the absence of vulnerabilities.

Database privileges, detailed kernel settings and additional Lynis recommendations require review against their corresponding raw assessment reports.

All remediated findings must undergo functional and security validation.
