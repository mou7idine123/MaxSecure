# STRIDE — Denial of Service

## Threat Inventory

| ID | Threat scenario | Target | Preliminary risk |
|---|---|---|---|
| D01 | Excessive HTTP requests | Nginx | High |
| D02 | Gunicorn worker exhaustion | Flask application | High |
| D03 | Excessive database connections | PostgreSQL | High |
| D04 | Memory exhaustion | Ubuntu Server | High |
| D05 | Disk exhaustion through uncontrolled logs | Filesystem | High |
| D06 | Repeated authentication requests | Login endpoint | High |
| D07 | Network traffic saturation | Virtual network | Medium |

## Existing Controls

- Nginx request body size restriction.
- Flask request body size restriction.
- Reverse proxy timeout configuration.
- Two Gunicorn workers.
- Systemd restart-on-failure policy.
- Recovery snapshots.

## Security Gaps

- HTTP rate limiting is not configured.
- Application authentication rate limiting is absent.
- UFW is inactive.
- Network intrusion prevention is not implemented.
- Resource limits require further evaluation.

## Planned Countermeasures

- Nginx request and connection limiting.
- Application login rate limiting.
- Firewall policies.
- Snort IPS rules for suitable network threats.
- Systemd resource controls.
- PostgreSQL connection limits.
- Log rotation.
- Resource monitoring and alerting.

## Validation Plan

- Measure normal application performance.
- Perform controlled low-volume load testing.
- Verify request limiting.
- Verify service recovery.
- Monitor CPU, RAM and disk usage.

## Safety Constraints

Availability testing must remain within the authorized laboratory.

Testing must use bounded workloads and avoid disrupting external systems.

## Status

Threat scenarios identified. Remediation pending.
