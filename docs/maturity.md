# AI Security Maturity Model

This proposed assessment model separates capability coverage from maturity, integration and effectiveness. It can evaluate an AI system, an organization's controls or a vendor product. For vendor evaluations, assess delivered capabilities and distinguish native functionality from integrations and roadmap claims.

| Rating | Definition |
|---|---|
| N/A | Not applicable, with documented rationale |
| U | Unknown or unverified; no sufficient evidence |
| 0 | Applicable capability confirmed absent |
| 1 | Limited or ad hoc implementation |
| 2 | Foundational implementation with defined scope |
| 3 | Mature implementation with operational evidence and repeatable validation |
| 4 | Advanced implementation with integrated, sustained effectiveness evidence |
| 5 | Differentiated implementation with demonstrable superior outcomes against relevant benchmarks |

For each applicable intersection, record owner, scope, evidence, evidence quality, maturity, required maturity, effectiveness metrics, residual risk and action. Suggested evidence categories: vendor assertion, documented capability, observed test, production evidence, independent validation. Do not equate marketing claims with verified performance. Do not score unknown as zero.

Report coverage and the number of unknown and non-applicable entries separately. If reporting a simple average, exclude U and N/A, disclose the denominator and avoid comparing averages with materially different coverage. Risk-prioritize gaps instead of relying on averages. A maturity score is not evidence of a competitive moat, certification or compliance.

Example measures: inventory coverage, unauthorized-action rejection rate in scoped tests, enforcement coverage, policy bypass test results, remediation time, evidence completeness and control regression rate. Define each denominator, scope, time window and acceptable threshold locally.

Use the [CSV assessment worksheet](../templates/assessment.csv).
