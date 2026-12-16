# Phase 03 — Threat Modeling

## 1. Executive Summary

This phase establishes the security threat model of the MaxSecure infrastructure before advanced security hardening.

The assessment combines asset identification, network reconnaissance, attack surface analysis, data flow modeling, trust boundary identification, STRIDE threat classification, risk assessment and security countermeasure planning.

## 2. Assessment Scope

| Component | Description |
|---|---|
| Target | MaxSecure2 |
| Operating system | Ubuntu Server 24.04 LTS |
| Network | 10.97.0.0/24 |
| Target IPv4 | 10.97.0.140 |
| Web server | Nginx |
| Application server | Gunicorn |
| Backend | Flask |
| Database | PostgreSQL |
| Assessment environment | Authorized private laboratory |
| Assessment date | December 16, 2026 |

## 3. Methodology

The assessment follows a structured threat modeling process:

1. Identify critical assets.
2. Inventory running services.
3. Analyze network and application attack surfaces.
4. Model data flows.
5. Identify trust boundaries.
6. Classify threats using STRIDE.
7. Evaluate likelihood and impact.
8. Define security countermeasures.
9. Automate infrastructure inventory.
10. Establish security implementation priorities.

## 4. Assessment Deliverables

| Metric | Result |
|---|---:|
| Identified assets | 16 |
| Identified trust boundaries | 12 |
| Documented data flows | 11 |
| TCP ports scanned | 65,535 |
| Open TCP ports observed | 2 |
| STRIDE threat scenarios | 37 |
| Planned security controls | 28 |

## 5. Network Exposure

The TCP reconnaissance assessment identified two externally reachable services from the physical laboratory host.

| Port | Service | State |
|---|---|---|
| 22/tcp | OpenSSH | Open |
| 80/tcp | Nginx | Open |
| 443/tcp | HTTPS | Closed |
| 5432/tcp | PostgreSQL | Closed |
| 8000/tcp | Gunicorn | Closed |

PostgreSQL and Gunicorn remain restricted to loopback interfaces.

The assessment does not establish comprehensive UDP or IPv6 exposure.

## 6. STRIDE Assessment

| Category | Identified scenarios |
|---|---:|
| Spoofing | 6 |
| Tampering | 6 |
| Repudiation | 5 |
| Information Disclosure | 7 |
| Denial of Service | 7 |
| Elevation of Privilege | 6 |
| Total | 37 |

These scenarios represent potential threats, not confirmed exploitable vulnerabilities.

## 7. Principal Security Findings

| ID | Finding | Planned remediation |
|---|---|---|
| F01 | Unencrypted HTTP communication | TLS deployment |
| F02 | UFW inactive | Host firewall configuration |
| F03 | Direct root SSH key authentication permitted by configuration | SSH hardening |
| F04 | Missing HTTP security headers | Nginx hardening |
| F05 | Web server version disclosure | Information minimization |
| F06 | Excessive application database ownership privileges | PostgreSQL privilege separation |
| F07 | Missing application authentication rate limiting | Authentication hardening |
| F08 | Network IDS/IPS not deployed | Snort deployment |
| F09 | Local security logs lack independent integrity protection | Security monitoring |
| F10 | Advanced application process confinement not implemented | AppArmor and Systemd sandboxing |

## 8. Risk Assessment

Risk scores are calculated using:

**Risk Score = Likelihood × Impact**

Both criteria use a five-point scale.

| Score | Classification |
|---|---|
| 1–4 | Low |
| 5–9 | Medium |
| 10–16 | High |
| 17–25 | Critical |

The complete risk register contains all 37 STRIDE scenarios.

Risk scores are preliminary qualitative estimates. They will be reassessed after security controls have been implemented and validated.

## 9. Security Strategy

MaxSecure adopts a defense-in-depth architecture based on complementary security controls.

The planned architecture includes:

- Host firewall and network filtering.
- SSH and operating system hardening.
- TLS encryption.
- PostgreSQL least privilege.
- Application authentication and authorization controls.
- AppArmor process confinement.
- Systemd sandboxing.
- Auditd system auditing.
- AIDE file integrity monitoring.
- Fail2ban authentication protection.
- Snort network intrusion detection and prevention.
- Centralized security logging.
- Independent backups.
- Automated vulnerability and secret scanning.
- Ansible infrastructure automation.
- DevSecOps CI/CD security validation.

## 10. Automation

Two reusable security assessment tools were introduced during this phase.

### Risk Calculator

`scripts/analysis/risk_calculator.py`

Capabilities:

- Parse the STRIDE risk register.
- Calculate risk scores.
- Validate risk classifications.
- Generate risk summaries.
- Identify prioritized threats.

### Security Inventory Collector

`scripts/audit/inventory.sh`

Capabilities:

- Collect operating system information.
- Identify running and enabled services.
- Inspect network interfaces and listening ports.
- Inspect SSH and firewall configuration.
- Review sensitive file permissions.
- Collect kernel security parameters.
- Identify installed security tools.
- Verify application health.
- Collect resource consumption information.

The inventory collector performs assessment operations without modifying security configurations.

## 11. Technical Evidence

The assessment retains machine-readable and human-readable evidence through source code, Markdown documentation, reconnaissance reports and automated inventory reports.

Screenshots are supplementary rather than mandatory evidence.

## 12. Supporting Documentation

| Document | Reference |
|---|---|
| Asset identification | [assets.md](threat-modeling/assets.md) |
| SSH baseline | [ssh-baseline.md](threat-modeling/ssh-baseline.md) |
| Firewall baseline | [firewall-baseline.md](threat-modeling/firewall-baseline.md) |
| Attack surface | [attack-surface.md](threat-modeling/attack-surface.md) |
| Data flow diagram | [data-flow-diagram.md](../architecture/data-flow-diagram.md) |
| Trust boundaries | [trust-boundaries.md](threat-modeling/trust-boundaries.md) |
| STRIDE analysis | [STRIDE documentation](threat-modeling/stride/) |
| Risk methodology | [risk-methodology.md](threat-modeling/risk-methodology.md) |
| Risk register | [risk-matrix.md](../reports/threat-modeling/risk-matrix.md) |
| Risk summary | [risk-summary.txt](../reports/threat-modeling/risk-summary.txt) |
| Countermeasures | [countermeasures.md](threat-modeling/countermeasures.md) |
| Defense-in-depth architecture | [defense-in-depth.md](../architecture/defense-in-depth.md) |
| Security control tracker | [control-tracker.md](../reports/security/control-tracker.md) |
| Infrastructure inventory | [pre-hardening-inventory.txt](../reports/threat-modeling/inventory/pre-hardening-inventory.txt) |

## 13. Assessment Limitations

- The assessment is restricted to the private laboratory environment.
- Threat scenarios are not equivalent to confirmed vulnerabilities.
- Risk likelihood values are qualitative estimates.
- No comprehensive vulnerability assessment has yet been performed.
- UDP and IPv6 exposure require further assessment.
- Operating system fingerprinting was inconclusive.
- Proposed security controls require implementation and effectiveness testing.

## 14. Conclusion

The threat modeling phase establishes a structured understanding of the MaxSecure attack surface, critical assets, trust boundaries and potential security threats.

The resulting risk register and security control matrix provide a roadmap for subsequent hardening, intrusion detection, security monitoring and automated security validation.

## 15. Next Phase

Phase 04 — Baseline Security Audit

The next phase will measure the current security posture using system auditing, configuration assessment, dependency analysis, static application security testing and network security validation.

The resulting baseline will support measurable before-and-after security comparisons.

**Status: Threat modeling completed. Security assessment and remediation pending.**
