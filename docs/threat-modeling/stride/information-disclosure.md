# STRIDE — Information Disclosure

## Threat Inventory

| ID | Threat scenario | Target | Preliminary risk |
|---|---|---|---|
| I01 | Interception of unencrypted HTTP traffic | User credentials | High |
| I02 | Session cookie interception | Authentication sessions | High |
| I03 | Exposure of environment secrets | Flask and PostgreSQL | Critical |
| I04 | Unauthorized access to another user's ticket | Business data | High |
| I05 | Software version disclosure | Nginx and SSH | Low |
| I06 | Accidental publication of credentials | GitHub repository | Critical |
| I07 | Unauthorized access to database backups | PostgreSQL data | High |

## Existing Controls

- Password hashing.
- Restricted environment file permissions.
- PostgreSQL loopback binding.
- Gunicorn loopback binding.
- Ticket ownership verification.
- Generic authentication error messages.
- Disabled Flask debug mode.
- Git secret exclusion rules.

## Security Gaps

- HTTP traffic is unencrypted.
- HTTP security headers are missing from the inspected landing page.
- Nginx version information is disclosed.
- Automated secret scanning is not implemented.
- Independent encrypted backups are not implemented.

## Planned Countermeasures

- HTTPS and TLS configuration.
- Secure session cookies.
- HTTP security headers.
- Reduced unnecessary server information disclosure.
- Gitleaks secret scanning.
- Database access hardening.
- Encrypted and access-controlled backups.

## Validation Plan

- Verify HTTPS encryption.
- Verify security response headers.
- Verify unauthorized ticket access is rejected.
- Verify secrets are excluded from Git.
- Verify restricted access to configuration files and backups.

## Status

Threat scenarios identified. Remediation pending.
