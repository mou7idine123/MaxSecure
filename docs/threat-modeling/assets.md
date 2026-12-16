# MaxSecure — Asset Identification

## Objective

Identify and classify the critical assets of the MaxSecure application infrastructure according to confidentiality, integrity and availability requirements.

## Asset Inventory

| Asset ID | Asset | Category | Confidentiality | Integrity | Availability |
|---|---|---|---|---|---|
| A01 | Ubuntu Server | Infrastructure | High | Critical | Critical |
| A02 | PostgreSQL database | Data | Critical | Critical | High |
| A03 | User credentials | Authentication | Critical | Critical | High |
| A04 | Flask secret key | Secrets | Critical | Critical | High |
| A05 | Database password | Secrets | Critical | Critical | High |
| A06 | Support tickets | Business data | High | High | High |
| A07 | Security events | Monitoring | High | Critical | High |
| A08 | Nginx configuration | Configuration | Medium | Critical | Critical |
| A09 | Application source code | Software | Low | Critical | High |
| A10 | SSH credentials | Administration | Critical | Critical | High |
| A11 | Systemd configuration | Configuration | Medium | Critical | High |
| A12 | Recovery snapshots | Recovery | High | Critical | High |
| A13 | GitHub repository | Development | Low | Critical | High |
| A14 | Environment configuration | Secrets | Critical | Critical | High |
| A15 | Network infrastructure | Infrastructure | Medium | High | Critical |
| A16 | User sessions | Authentication | Critical | Critical | High |

## Critical Assets

The highest-priority assets include authentication credentials, application secrets, database contents, system configurations and security event records.

Compromise of these assets could result in unauthorized access, data manipulation, privilege escalation or service disruption.

## Existing Security Controls

- Dedicated application service account.
- Restricted filesystem permissions.
- Password hashing using scrypt.
- Database access through a dedicated PostgreSQL role.
- Loopback binding for Gunicorn and PostgreSQL.
- Role-based access control.
- CSRF protection.
- Application security event logging.
- Recovery snapshots.

## Scope

This asset inventory covers the currently deployed MaxSecure infrastructure.

Future components, including Snort IDS/IPS, container workloads and CI/CD pipelines, will be incorporated into the threat model when deployed.

## Classification Method

Assets are classified using four levels:

- Low
- Medium
- High
- Critical

These classifications represent preliminary security requirements and will be refined during the risk assessment phase.
