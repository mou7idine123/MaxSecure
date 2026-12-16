# MaxSecure — Risk Assessment Register

## Assessment Information

- Assessment date: December 16, 2026
- Environment: MaxSecure2
- Methodology: STRIDE
- Scoring model: Likelihood × Impact
- Assessment stage: Pre-hardening
- Scope: Private cybersecurity laboratory

## Spoofing

| ID | Threat | L | I | Score | Risk |
|---|---|---:|---:|---:|---|
| S01 | Compromised user credentials | 3 | 4 | 12 | High |
| S02 | Compromised administrator credentials | 3 | 5 | 15 | High |
| S03 | Session cookie theft over HTTP | 4 | 5 | 20 | Critical |
| S04 | Compromised SSH private key | 2 | 5 | 10 | High |
| S05 | Forged forwarding headers | 2 | 3 | 6 | Medium |
| S06 | Compromised database credentials | 2 | 5 | 10 | High |

## Tampering

| ID | Threat | L | I | Score | Risk |
|---|---|---:|---:|---:|---|
| T01 | Unauthorized ticket modification | 2 | 4 | 8 | Medium |
| T02 | Application source code modification | 2 | 5 | 10 | High |
| T03 | Unauthorized database schema changes | 3 | 5 | 15 | High |
| T04 | System configuration tampering | 2 | 5 | 10 | High |
| T05 | Security event modification or deletion | 3 | 5 | 15 | High |
| T06 | Malicious repository modification | 2 | 5 | 10 | High |

## Repudiation

| ID | Threat | L | I | Score | Risk |
|---|---|---:|---:|---:|---|
| R01 | Denial of sensitive user actions | 3 | 3 | 9 | Medium |
| R02 | Denial of administrative actions | 3 | 4 | 12 | High |
| R03 | Evidence deletion after compromise | 3 | 5 | 15 | High |
| R04 | Incorrect client IP attribution | 2 | 3 | 6 | Medium |
| R05 | Incomplete privileged operation auditing | 4 | 4 | 16 | High |

## Information Disclosure

| ID | Threat | L | I | Score | Risk |
|---|---|---:|---:|---:|---|
| I01 | Unencrypted HTTP interception | 4 | 5 | 20 | Critical |
| I02 | Session cookie interception | 4 | 5 | 20 | Critical |
| I03 | Environment secret exposure | 3 | 5 | 15 | High |
| I04 | Unauthorized ticket access | 2 | 4 | 8 | Medium |
| I05 | Software version disclosure | 5 | 1 | 5 | Medium |
| I06 | Accidental GitHub secret publication | 3 | 5 | 15 | High |
| I07 | Unauthorized backup access | 2 | 5 | 10 | High |

## Denial of Service

| ID | Threat | L | I | Score | Risk |
|---|---|---:|---:|---:|---|
| D01 | Excessive HTTP requests | 4 | 4 | 16 | High |
| D02 | Gunicorn worker exhaustion | 4 | 4 | 16 | High |
| D03 | Database connection exhaustion | 3 | 4 | 12 | High |
| D04 | Memory exhaustion | 3 | 5 | 15 | High |
| D05 | Disk exhaustion through logs | 3 | 4 | 12 | High |
| D06 | Repeated authentication requests | 4 | 4 | 16 | High |
| D07 | Virtual network saturation | 2 | 4 | 8 | Medium |

## Elevation of Privilege

| ID | Threat | L | I | Score | Risk |
|---|---|---:|---:|---:|---|
| E01 | Standard user gains admin privileges | 2 | 5 | 10 | High |
| E02 | Unauthorized administrative access | 2 | 5 | 10 | High |
| E03 | Excessive database privileges following compromise | 3 | 5 | 15 | High |
| E04 | Unauthorized root privilege escalation | 2 | 5 | 10 | High |
| E05 | Compromised SSH root credentials | 2 | 5 | 10 | High |
| E06 | Application process escapes restrictions | 2 | 5 | 10 | High |

## Assessment Limitations

The identified scenarios represent potential threats rather than confirmed exploitable vulnerabilities.

Likelihood scores are qualitative estimates based on the current architecture and assumed attacker capabilities.

Several threat scenarios overlap across STRIDE categories. Consequently, the number of recorded scenarios does not represent the number of independent vulnerabilities.

Risk scores will be refined following the baseline security audit.

## Residual Risk

Residual risk scores will be calculated after security controls have been implemented and validated.
