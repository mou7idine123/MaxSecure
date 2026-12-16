# SSH Security Baseline

## Current Configuration

| Parameter | Observed value |
|---|---|
| Port | 22 |
| MaxAuthTries | 6 |
| PermitRootLogin | without-password |
| PubkeyAuthentication | yes |
| PasswordAuthentication | no |
| PermitEmptyPasswords | no |

## Positive Security Controls

- SSH password authentication is disabled.
- Public key authentication is enabled.
- Empty passwords are prohibited.

## Security Findings

### SSH-001 — Direct Root Authentication

Direct root authentication remains permitted through supported non-password authentication methods, including public keys.

Recommended remediation: disable direct root SSH authentication.

### SSH-002 — Authentication Attempts

The maximum number of authentication attempts per connection is currently six.

Recommended remediation: evaluate reducing the limit to three attempts during SSH hardening.

## Status

Baseline assessment completed. No SSH configuration changes were applied during this assessment.

Remediation is scheduled for Phase 06 — SSH Hardening.
