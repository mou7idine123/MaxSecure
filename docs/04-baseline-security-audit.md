# Phase 04 — Baseline Security Audit

## Objective

Establish a measurable security baseline before implementing infrastructure hardening.

## Assessment Tools

| Tool | Purpose |
|---|---|
| Lynis | Linux security auditing |
| Nmap | Network exposure assessment |
| systemd-analyze | Service confinement assessment |
| stat and find | Filesystem permission auditing |
| sysctl | Kernel security assessment |
| Bandit | Static application security testing |
| pip-audit | Software composition analysis |
| Gitleaks | Secret detection |
| Nikto | Web server security assessment |
| PostgreSQL | Database configuration and privilege assessment |

## Key Results

- 65,535 TCP ports assessed.
- Two TCP ports observed open.
- MaxSecure systemd exposure score: 9.2.
- Nine sensitive filesystem paths inspected.
- 480 Python source lines assessed by Bandit.
- Zero Bandit findings.
- Zero known dependency vulnerabilities reported by pip-audit.
- Zero secrets reported by Gitleaks.
- Missing HTTP security headers identified.
- CycloneDX software bill of materials generated.

## Automation

The baseline summary generator consolidates security assessment results into a single report.

Script: `scripts/analysis/baseline_summary.py`

## Deliverables

- [Security findings register](../reports/baseline/security-findings.md)
- [Consolidated baseline report](../reports/baseline/final-summary.txt)
- [Technical assessment reports](../reports/baseline/)

## Conclusion

The baseline security audit establishes the initial security posture of MaxSecure and identifies remediation priorities.

The results indicate that application-level security measures are already present, while operating system confinement, network protection and transport encryption require further improvement.

Automated assessment results must be interpreted within their respective detection capabilities and assessment scope.

## Next Phase

Phase 05 — Linux Operating System Hardening
