
# 🛡️ MaxSecure

### Maximum Defense. Minimum Resources.

![Status](https://img.shields.io/badge/Status-In%20Development-orange)
![Ubuntu](https://img.shields.io/badge/Ubuntu-24.04%20LTS-E95420)
![RAM](https://img.shields.io/badge/RAM-2GB-blue)
![License](https://img.shields.io/badge/License-MIT-green)

## Overview

MaxSecure is a hands-on cybersecurity and DevSecOps engineering project focused on building a hardened, resource-efficient Linux server under a strict 2 GB RAM constraint.

The project explores defense-in-depth by implementing, testing and automating security controls across multiple infrastructure layers.

Rather than relying solely on theoretical security recommendations, MaxSecure aims to demonstrate measurable security improvements through real-world laboratory testing, security audits and authentic technical evidence.

## Objectives

- Reduce the Linux server attack surface.
- Implement CIS-inspired system hardening.
- Secure network services and administrative access.
- Detect and respond to suspicious activity.
- Secure containerized applications.
- Implement backup and disaster recovery strategies.
- Automate infrastructure provisioning and hardening.
- Integrate security into CI/CD pipelines.
- Measure security improvements and resource consumption.

## Laboratory Environment

| Component | Specification |
|---|---|
| Operating System | Ubuntu Server 24.04 LTS |
| Virtualization | Multipass |
| RAM | 2 GB |
| CPU | 2 vCPUs |
| Storage | 25 GB |
| Virtual Machines | 1 |
| Testing Environment | Physical Ubuntu Host |

## Methodology

1. Establish a security and performance baseline.
2. Define the threat model.
3. Implement defense-in-depth security controls.
4. Validate configurations through controlled security testing.
5. Collect authentic technical evidence.
6. Automate repeatable configurations.
7. Compare final results against the initial baseline.

## Documentation

Technical documentation, configuration explanations, security reports and real screenshots will be published progressively throughout the project.

## Security Benchmarks

| Metric | Baseline | Final |
|---|---|---|
| Lynis Hardening Index | Pending | Pending |
| Idle RAM Usage | Pending | Pending |
| Exposed Network Ports | Pending | Pending |
| Known Vulnerabilities | Pending | Pending |
| Threat Detection Time | Pending | Pending |
| Backup Restoration | Pending | Pending |

## Project Status

🚧 Currently under active development.

## Security Disclaimer

All security testing is conducted exclusively against personally controlled laboratory infrastructure for educational and defensive security purposes.

MaxSecure does not claim to provide absolute security. Its objective is measurable risk reduction, reproducibility and continuous security improvement.

## License

This project is licensed under the MIT License.

## MaxSecure Portal

MaxSecure Portal is a functional enterprise-style IT support application deployed as the target environment for the MaxSecure cybersecurity and DevSecOps laboratory.

### Application Stack

| Layer | Technology |
|---|---|
| Operating System | Ubuntu Server 24.04 LTS |
| Reverse Proxy | Nginx |
| WSGI Server | Gunicorn |
| Backend | Python Flask |
| Database | PostgreSQL |
| Authentication | Flask-Login |
| Service Management | Systemd |

### Application Preview

![MaxSecure Portal](evidence/screenshots/02-application-deployment/11-user-dashboard.png)

### Security Features

- Role-based access control
- Scrypt password hashing
- Parameterized SQL queries
- CSRF protection
- Ticket ownership verification
- Dedicated non-root service account
- Protected environment secrets
- Application security event monitoring

### Security Event Monitoring

![Security Events](evidence/screenshots/02-application-deployment/13-security-events.png)

### Project Progress

- [x] Phase 00 — Project Initialization
- [x] Phase 01 — Infrastructure Provisioning
- [x] Phase 02 — Application Deployment
- [x] Phase 03 — Threat Modeling
- [x] Phase 04 — Baseline Security Audit
- [ ] Phase 05 — Linux OS Hardening
- [ ] Phase 06 — SSH Hardening
- [ ] Phase 07 — Firewall and Network Hardening
- [ ] Phase 08 — Kernel Hardening
- [ ] Phase 09 — PostgreSQL Hardening
- [ ] Phase 10 — Nginx Hardening and TLS
- [ ] Phase 11 — Web Application Security
- [ ] Phase 12 — Auditd and AIDE
- [ ] Phase 13 — Docker Security
- [ ] Phase 14 — Snort IDS
- [ ] Phase 15 — Snort IPS
- [ ] Phase 16 — Custom Intrusion Detection Rules
- [ ] Phase 17 — Security Monitoring and Incident Response
- [ ] Phase 18 — Backup and Disaster Recovery
- [ ] Phase 19 — Security Testing and Defense Validation
- [ ] Phase 20 — Ansible Automation
- [ ] Phase 21 — DevSecOps CI/CD Pipeline
- [ ] Phase 22 — Security Benchmarking
- [ ] Phase 23 — Final Documentation

### Technical Documentation

| Phase | Documentation |
|---|---|
| 00 | [Project Initialization](docs/00-initialization.md) |
| 01 | [Infrastructure Provisioning](docs/01-infrastructure.md) |
| 02 | [Application Deployment](docs/02-application-deployment.md) |
| 03 | [Threat Modeling](docs/03-threat-modeling.md) |
| 04 | [Baseline Security Audit](docs/04-baseline-security-audit.md) |
> MaxSecure is an authorized cybersecurity laboratory designed for educational experimentation, defensive security engineering and DevSecOps practice.

### Threat Modeling Results

| Metric | Result |
|---|---:|
| Critical assets identified and classified | 16 |
| Trust boundaries | 12 |
| STRIDE threat scenarios | 37 |
| Planned security controls | 28 |
| TCP ports assessed | 65,535 |
| Automated assessment tools | 2 |

