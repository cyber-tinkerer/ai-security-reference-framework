# AISuRF canonical reference snapshot

Source: framework v0.1.0, commit a968e1f7e49ce4e6e79f01a94c1c9dde46c0c380. Operational draft 0.1.1 does not change the canonical axes. Regenerate this snapshot when canonical files change.

## Source: docs/cube.md

# AI Security Cube

The cube combines nine security domains (WHAT), six application contexts (WHERE), and six operating modes (HOW). It defines 324 possible assessment intersections, not 324 mandatory controls. Contexts and modes can overlap; record each applicable combination. Non-applicable intersections require justification.

## Application contexts

| ID | Context | Examples |
|---|---|---|
| A | AI-assisted engineering & development | Coding agents, CI/CD, SRE, infrastructure automation |
| B | Citizen development | Low-code and no-code AI workflows, business-built agents |
| C | Internal AI applications | Internal assistants, RAG, operational agents |
| D | External AI applications | Public APIs, customer-facing products and production agents |
| E | AI research & model development | Datasets, training, fine-tuning, evaluations and artifacts |
| F | AI infrastructure & platforms | Inference, orchestration, gateways, MCP and shared services |

## Operating modes

| ID | Mode | Description |
|---|---|---|
| L0 | Non-agentic | Model, dataset or service without delegated execution authority |
| L1 | Assist | Generate information, recommendations or content |
| L2 | Read | Retrieve information from authorized resources |
| L3 | Propose | Prepare actions requiring external approval |
| L4 | Execute | Perform actions within delegated authority |
| L5 | Orchestrate | Coordinate agents, tools and workflows autonomously |

Modes are descriptive, not ordinal risk scores. An orchestrator may have less privilege than an execution agent; a non-agentic poisoned model may have extensive downstream impact. An AI system may occupy several modes.

## Cross-cutting risk modifiers

Consider data sensitivity, privilege, business criticality, exposure, reversibility, blast radius, persistence, regulatory obligations and physical impact. Apply relevant controls throughout research, data acquisition, training, development, testing, deployment, operation and retirement. Lifecycle stages are cross-cutting considerations rather than another mandatory cube axis.

See the functional domains section below and the canonical repository's examples/scenarios.md.

---

## Source: docs/domains.md

# Functional domains

The nine domains describe complementary security capabilities. They are not mutually exclusive control ownership boundaries. Examples and evidence below are illustrative, not mandatory requirements.

| ID / Domain | Scope | Example controls | Example evidence |
|---|---|---|---|
| D1 Threat research & intelligence | AI-specific threats, misuse and adversarial techniques | Threat modeling, attack research, threat intelligence | Threat models, reproducible findings, intelligence updates |
| D2 Discovery & exposure management | Models, data, agents, tools, identities, dependencies and attack surfaces | Inventory, permission mapping, shadow AI discovery | Asset inventory, dependency graph, exposure findings |
| D3 Model, data & supply-chain security | Authenticity, provenance, confidentiality and integrity of AI components and information | Artifact signing, dataset lineage, dependency verification, model scanning, RAG and memory integrity | Signed manifests, lineage records, integrity tests, approved component inventory |
| D4 Identity & authentication | Human, workload, service, agent and tool identities and delegation | Cryptographic identity verification, short-lived credentials, delegation verification | Authentication traces, credential lifecycle records, identity attestations |
| D5 Authorization & policy management | Permitted access, actions, delegation and business constraints | Least privilege, resource-level policy, transaction limits, policy versioning, approvals | Policy definitions, approval records, authorization test results |
| D6 Adversarial testing & validation | Exploitability and effectiveness of AI security boundaries | Red teaming, poisoning evaluations, authorization bypass tests | Reproducible test results, remediation and retest evidence |
| D7 Security protection & enforcement | Protection of AI assets and enforcement throughout the lifecycle | Action-level enforcement, isolation, runtime detection, data protection, containment and recovery | Enforcement logs, coverage tests, response and recovery evidence |
| D8 Continuous assurance | Sustained control effectiveness, accountability and auditability | Control monitoring, evidence collection, independent validation | Audit records, effectiveness metrics, exception reviews |
| D9 Compounding intelligence | Improve research, policies, testing and protection from observed outcomes | Feedback from incidents, near misses, evaluations and execution traces | Validated improvement metrics, regression tests, approved change records |

## Domain 3 rationale

Component trust differs from identity and execution trust. A correctly authenticated agent with legitimate permissions can still be compromised through a malicious dependency or poisoned information. Examples include tampered model weights, poisoned training datasets, manipulated RAG documents, persistent memory poisoning, compromised MCP tools, untrusted model adapters and malicious AI software dependencies.

Cryptographic signatures establish authenticity or integrity relative to a trusted reference, not absence of malicious behavior. Combine provenance verification with behavioral testing and risk-based approval.

## Domain boundaries

D2 inventories components and maps exposure; D3 establishes and maintains component trust; D4 verifies identities; D5 determines permitted access and actions; D6 challenges controls; D7 protects assets and enforces decisions; D8 assesses effectiveness; D9 improves the system. D1 informs all domains. Conventional security controls remain necessary where applicable.

---

## Source: docs/maturity.md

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

Use the canonical repository's templates/assessment.csv worksheet when available.

---

## Source: docs/flywheel.md

# AI Security Flywheel

The operating model links the nine functional domains through feedback from observed security and execution outcomes. The sequence is conceptual; identity verification, authorization and enforcement also occur at runtime. Integrity and assurance operate throughout the lifecycle.

```mermaid
flowchart TD
 D1[D1 Threat research] --> D2[D2 Discovery]
 D2 --> D3[D3 Component security]
 D3 --> D4[D4 Identity and authentication]
 D4 --> D5[D5 Authorization and policy]
 D5 --> D6[D6 Adversarial validation]
 D6 --> D7[D7 Protection and enforcement]
 D7 --> D8[D8 Continuous assurance]
 D8 --> D9[D9 Compounding intelligence]
 D9 -. New attack patterns .-> D1
 D9 -. New assets and relationships .-> D2
 D9 -. Integrity failures .-> D3
 D9 -. Identity anomalies .-> D4
 D9 -. Policy recommendations .-> D5
 D9 -. Regression tests .-> D6
 D9 -. Validated protection updates .-> D7
```

## Runtime decision pattern

1. Authenticate the requesting principal and validate relevant delegation.
2. Evaluate explicit authorization constraints using trusted context.
3. Assess contextual security risk; adaptive intelligence may restrict access but must not expand established authority on its own.
4. Enforce the decision at an appropriate, non-bypassable control point; handle approval, denial and failure modes according to policy.
5. Record relevant decision and outcome evidence with appropriate data protection.
6. Use authorized telemetry to improve testing, controls and recommendations. Material policy changes require established governance and approval.

Feedback may be local to one deployment. Cross-customer learning requires appropriate data rights, privacy safeguards and measurable benefit; it is neither mandatory nor presumed.
