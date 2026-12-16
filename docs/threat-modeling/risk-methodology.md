# MaxSecure — Risk Assessment Methodology

## Objective

Establish a consistent methodology for evaluating and prioritizing the threats identified during STRIDE threat modeling.

## Risk Calculation

Risk Score = Likelihood × Impact

Both likelihood and impact are evaluated using a five-point scale.

## Likelihood Scale

| Score | Classification |
|---|---|
| 1 | Rare |
| 2 | Unlikely |
| 3 | Possible |
| 4 | Likely |
| 5 | Almost Certain |

## Impact Scale

| Score | Classification |
|---|---|
| 1 | Negligible |
| 2 | Minor |
| 3 | Moderate |
| 4 | Major |
| 5 | Severe |

## Risk Classification

| Score | Risk level |
|---|---|
| 1–4 | Low |
| 5–9 | Medium |
| 10–16 | High |
| 17–25 | Critical |

## Assessment Principles

Risk scores consider the current infrastructure, existing security controls, potential attack prerequisites and consequences of successful compromise.

The assessment assumes a private laboratory environment with no intentional public Internet exposure.

Scores are preliminary qualitative estimates rather than experimentally measured probabilities.

## Risk Treatment

- Critical: prioritize remediation.
- High: implement appropriate security controls.
- Medium: evaluate mitigation and monitor exposure.
- Low: document, monitor or accept with justification.

## Risk Reassessment

Following security hardening, each threat will be reassessed to determine its residual risk.

The effectiveness of implemented controls will be evaluated through security testing, configuration auditing and benchmarking.
