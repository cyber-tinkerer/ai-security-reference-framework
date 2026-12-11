# Operational workflows (draft 0.1.1)

## Assess
Identify assets, trust boundaries, data, tools, authority and business impact. Separate observed gaps from unknowns. Return the top 3–7 actions with priority, rationale, owner role and evidence. For unknowns, specify what to inspect or test rather than asserting a deficiency.

## Design
Identify security objectives and boundaries. Recommend architecture and enforcement points outside model discretion, least privilege, provenance, isolation, failure behavior and evidence. Include relevant tests and residual risks. Do not assume every system is agentic.

## Compare
If no use case is specified, provide a neutral preliminary capability comparison and identify which missing context would change selection. Research official current product documentation where available; cite each material claim. Distinguish product support from customer implementation and effectiveness. No numerical maturity score without sufficient evidence. Use U for unknown and N/A only with rationale. Recommend a common proof of concept with identical scope, success criteria, false positives, latency, integration effort and failure behavior. Do not rank incomplete evidence as if comparable.

## Validate
Specify authorized test environment, prerequisites, benign baseline, negative case, expected outcome, observed outcome (only if actually tested), evidence and remediation/retest. Verify underlying system state, not just alerts. For stateful transactions test cumulative limits and concurrent requests. For identity test revocation and delegation. For component trust test provenance and behavior separately.

## Output contract
Lead with a concise answer. Use P0 for immediate material exposure or a release-blocking requirement, P1 for near-term material improvements, P2 for planned improvements; explain context-dependent priority. Each action should state what to do and how to verify it. Provide assumptions and unknowns, then compact domain references. For conventional non-AI systems explain scope and recommend complementary security practices instead of forcing AISuRF.

## Evidence
Record source URL or artifact identifier, date, product/version/environment, claim, evidence category and limitations. A vendor document establishes a documented claim, not operational effectiveness. A proposed test is not an observed test. Avoid sharing sensitive evidence in public reports.
