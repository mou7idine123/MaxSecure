# STRIDE — Elevation of Privilege

## Threat Inventory

| ID | Threat scenario | Target | Preliminary risk |
|---|---|---|---|
| E01 | Standard user gains administrator privileges | Flask application | Critical |
| E02 | Unauthorized access to administrative endpoints | Portal administration | High |
| E03 | Application compromise leads to excessive database privileges | PostgreSQL | High |
| E04 | Local account gains unauthorized root privileges | Ubuntu Server | Critical |
| E05 | Compromised SSH root credentials | System administration | Critical |
| E06 | Application compromise escapes its process restrictions | Linux host | High |

## Existing Controls

- Dedicated non-root Linux application account.
- Dedicated PostgreSQL application role.
- Server-side role-based authorization.
- Registration assigns the standard user role.
- Root-owned application source code.
- Restricted application file permissions.

## Security Gaps

- Direct root SSH public key authentication remains permitted.
- Application database role owns its database.
- Advanced Systemd sandboxing is not implemented.
- Application-specific AppArmor confinement is not implemented.
- Comprehensive privilege auditing remains pending.

## Planned Countermeasures

- Disable direct root SSH authentication.
- Audit sudo privileges.
- Separate database ownership from runtime permissions.
- Implement Systemd security restrictions.
- Configure application-specific AppArmor confinement.
- Audit privileged operations using Auditd.
- Perform dependency and vulnerability assessments.

## Validation Plan

- Verify standard users receive HTTP 403 on administrative routes.
- Verify registration cannot assign administrative roles.
- Verify the application process cannot modify protected system files.
- Verify database runtime permissions follow least privilege.
- Verify direct root SSH authentication is disabled after hardening.

## Status

Threat scenarios identified. Remediation pending.
