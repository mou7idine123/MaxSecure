# STRIDE — Spoofing

## Objective

Identify threats involving identity impersonation and unauthorized authentication within the MaxSecure infrastructure.

## Threat Inventory

| ID | Threat scenario | Target | Preliminary risk |
|---|---|---|---|
| S01 | Compromised user credentials | Portal authentication | High |
| S02 | Compromised administrator credentials | Administration dashboard | High |
| S03 | Session cookie theft over HTTP | User sessions | High |
| S04 | Compromised SSH private key | System administration | High |
| S05 | Forged forwarding headers from an untrusted local process | Security event attribution | Medium |
| S06 | Compromised database credentials | PostgreSQL authentication | High |

## Existing Controls

- Scrypt password hashing.
- Flask-Login authentication.
- SSH public key authentication.
- Disabled SSH password authentication.
- Dedicated PostgreSQL application identity.
- Restricted environment file permissions.
- Nginx forwarding header replacement.

## Identified Security Gaps

- HTTPS is not implemented.
- Login rate limiting is not implemented.
- Multi-factor authentication is not implemented.
- Session cookies are not yet restricted to HTTPS.
- Direct root SSH authentication remains permitted through public keys.

## Planned Countermeasures

- TLS encryption.
- Secure session cookies.
- Application authentication rate limiting.
- Administrative multi-factor authentication as a future enhancement.
- Disable direct root SSH login.
- SSH key management.
- Fail2ban integration with appropriate authentication logs.
- Snort detection of supported suspicious network patterns.

## Validation Plan

- Verify rejection of invalid credentials.
- Verify authentication rate limiting.
- Verify HTTPS and secure cookie configuration.
- Verify unauthorized SSH authentication is rejected.
- Verify client-supplied forwarding headers are replaced by Nginx.

## Status

Threat scenarios identified. Countermeasure implementation is pending.
