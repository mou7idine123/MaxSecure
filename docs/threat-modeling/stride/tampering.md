# STRIDE — Tampering

## Threat Inventory

| ID | Threat scenario | Target | Preliminary risk |
|---|---|---|---|
| T01 | Unauthorized ticket modification | PostgreSQL tickets | High |
| T02 | Modification of application source code | Flask application | High |
| T03 | Unauthorized database schema changes | PostgreSQL | High |
| T04 | Modification of system configuration | Ubuntu Server | Critical |
| T05 | Modification or deletion of security events | Security logs | High |
| T06 | Malicious source code modification | GitHub repository | High |

## Existing Controls

- Root-owned application source code.
- Restricted filesystem permissions.
- Parameterized SQL queries.
- CSRF protection.
- Ticket ownership verification.
- Role-based authorization.
- Git version control.

## Security Gaps

- Application database role owns its database.
- No file integrity monitoring.
- No independent tamper-resistant logging.
- No automated source code security checks.

## Planned Countermeasures

- AIDE file integrity monitoring.
- Auditd monitoring of sensitive files.
- PostgreSQL ownership and runtime privilege separation.
- AppArmor process confinement.
- Systemd service sandboxing.
- Protected GitHub branches and CI security checks.

## Validation Plan

- Verify unauthorized file modifications are rejected.
- Verify file integrity changes generate alerts.
- Verify unauthorized ticket updates are rejected.
- Verify database runtime permissions prevent schema modification.

## Status

Threat scenarios identified. Remediation pending.

