#!/usr/bin/env python3

"""Generate the MaxSecure pre-hardening security summary."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = ROOT / "reports" / "baseline"


def read_report(path):
    try:
        return path.read_text().strip()
    except OSError:
        return "Report unavailable"


def read_json(path):
    try:
        return json.loads(path.read_text())
    except (OSError, ValueError):
        return None


def section(title):
    print(f"\n{'=' * 60}")
    print(title)
    print("=" * 60)


section("MAXSECURE - BASELINE SECURITY ASSESSMENT")

section("01 - LYNIS")

lynis = read_report(BASE / "lynis/summary.txt")

for line in lynis.splitlines():
    if line.startswith((
        "hardening_index=",
        "tests_performed=",
        "lynis_version="
    )):
        print(line)

print("Warnings:", lynis.count("warning[]="))
print("Suggestions:", lynis.count("suggestion[]="))

section("02 - SYSTEMD EXPOSURE")

print(read_report(BASE / "systemd/summary.txt"))

section("03 - BANDIT SAST")

bandit = read_json(BASE / "bandit/report.json")

if isinstance(bandit, dict):
    metrics = bandit.get("metrics", {}).get("_totals", {})

    print("Lines scanned:", metrics.get("loc", "Unknown"))
    print("Findings:", len(bandit.get("results", [])))
    print("Low:", metrics.get("SEVERITY.LOW", "Unknown"))
    print("Medium:", metrics.get("SEVERITY.MEDIUM", "Unknown"))
    print("High:", metrics.get("SEVERITY.HIGH", "Unknown"))
else:
    print("Report unavailable or invalid")

section("04 - PIP-AUDIT SCA")

audit = read_json(BASE / "pip-audit/report.json")

if isinstance(audit, dict) and "dependencies" in audit:
    dependencies = audit["dependencies"]

    vulnerabilities = sum(
        len(package.get("vulns", []))
        for package in dependencies
    )

    skipped = sum(
        "skip_reason" in package
        for package in dependencies
    )

    print("Dependencies listed:", len(dependencies))
    print("Known vulnerability entries:", vulnerabilities)
    print("Skipped dependencies:", skipped)
else:
    print("Report unavailable or unsupported format")

section("05 - GITLEAKS")

print(read_report(BASE / "gitleaks/summary.txt"))

section("06 - HTTP SECURITY HEADERS")

print(read_report(BASE / "nikto/http-headers.txt"))

section("07 - DATABASE PRIVILEGES")

print(read_report(
    BASE / "postgresql/table-privileges.txt"
))

section("08 - REPORT AVAILABILITY")

for directory in sorted(BASE.iterdir()):
    if directory.is_dir():
        count = sum(
            path.is_file()
            for path in directory.rglob("*")
        )

        print(f"{directory.name:<20} {count} report files")

section("ASSESSMENT COMPLETED")

print("Baseline results collected.")
print("Security remediation and validation pending.")
