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
