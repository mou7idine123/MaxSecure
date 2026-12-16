#!/usr/bin/env python3

from collections import Counter
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]

REPORT = ROOT / "reports/threat-modeling/risk-matrix.md"


def classify(score):
    if score >= 17:
        return "Critical"
    if score >= 10:
        return "High"
    if score >= 5:
        return "Medium"
    return "Low"


def load_risks():
    risks = []

    for line in REPORT.read_text().splitlines():

        if not re.match(r"^\|\s*[STRIDE]\d{2}\s*\|", line):
            continue

        fields = [
            value.strip()
            for value in line.strip("|").split("|")
        ]

        threat_id, threat, likelihood, impact, recorded, level = fields

        likelihood = int(likelihood)
        impact = int(impact)

        if not 1 <= likelihood <= 5 or not 1 <= impact <= 5:
            raise ValueError(f"Invalid risk scale: {threat_id}")

        score = likelihood * impact
        calculated_level = classify(score)

        if score != int(recorded) or calculated_level != level:
            raise ValueError(f"Inconsistent risk score: {threat_id}")

        risks.append({
            "id": threat_id,
            "threat": threat,
            "score": score,
            "level": calculated_level
        })

    return risks


def main():
    risks = load_risks()
    counts = Counter(risk["level"] for risk in risks)

    print("=" * 55)
    print("MAXSECURE - RISK ASSESSMENT SUMMARY")
    print("=" * 55)

    print(f"Total threats: {len(risks)}")

    for level in ["Critical", "High", "Medium", "Low"]:
        print(f"{level:10}: {counts[level]}")

    print("\nTop 10 prioritized risks:")

    ranked = sorted(
        risks,
        key=lambda risk: risk["score"],
        reverse=True
    )

    for risk in ranked[:10]:
        print(
            f"{risk['id']} | "
            f"{risk['score']:2}/25 | "
            f"{risk['level']} | "
            f"{risk['threat']}"
        )


if __name__ == "__main__":
    main()

