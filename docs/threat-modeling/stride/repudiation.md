# STRIDE — Repudiation

## Threat Inventory

| ID | Threat scenario | Target | Preliminary risk |
|---|---|---|---|
| R01 | User denies performing a sensitive action | Application | Medium |
| R02 | Administrator denies modifying a ticket | Administration | High |
| R03 | Attacker deletes evidence after compromise | Security logs | High |
| R04 | Incorrect client IP attribution | Application logs | Medium |
| R05 | Incomplete records of privileged operations | Ubuntu Server | High |

## Existing Controls

- Application security events table.
- Systemd journal.
- Nginx access and error logs.
- SSH authentication logs.
- Event timestamps and user identifiers.

## Security Gaps

- Logs are stored locally.
- No centralized log collection.
- No independent log integrity protection.
- Comprehensive privileged operation auditing is not implemented.

## Planned Countermeasures

- Auditd security auditing.
- Persistent journal configuration.
- Centralized log collection.
- Time synchronization verification.
- Log retention policies.
- Security event correlation.
- Restricted access to security logs.

## Validation Plan

- Verify authentication events are recorded.
- Verify administrative operations generate audit records.
- Verify accurate timestamps.
- Verify client IP attribution through Nginx.
- Verify unauthorized users cannot modify protected logs.

## Status

Threat scenarios identified. Remediation pending.
