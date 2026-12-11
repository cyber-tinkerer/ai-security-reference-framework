# AI Security Reference Framework (AISuRF)

**Trusted AI at Any Scale**

Version: **0.1.1 — proposed community review draft**

AISuRF is a vendor-neutral, technology-independent reference framework for designing, assessing and continuously improving the security of AI systems throughout their lifecycle.

## Use AISuRF

**Describe your AI security challenge. Get prioritized actions and evidence requirements.**

[Start with your preferred AI assistant](USE-AISURF.md) · [Portable skill source](skills/aisurf/SKILL.md)

No need to learn the cube first. Native provider integrations are pending verification.

## Scope: Security for AI

AISuRF protects AI systems themselves: models, data, agents, identities, tools, workloads, policies, dependencies and execution environments. It applies to individuals, startups, engineering teams, research institutions and organizations of any size. It covers traditional ML, generative AI and autonomous systems. Using AI to secure other systems is outside scope as a security function; securing those AI-powered security systems is in scope.

AISuRF complements conventional cybersecurity, privacy, governance, regulatory compliance and functional safety frameworks. It is not a certification scheme, exhaustive control catalog or established industry standard.

## Three interconnected models

| Model | Purpose |
|---|---|
| [AI Security Cube](docs/cube.md) | Define what security capabilities apply, where, and in which operating modes. |
| [AI Security Flywheel](docs/flywheel.md) | Connect security capabilities through continuous evidence and learning. |
| [AI Security Maturity Model](docs/maturity.md) | Evaluate coverage, maturity, integration and effectiveness using evidence. |

## Nine functional domains

| ID | Domain | Fundamental question |
|---|---|---|
| D1 | Threat research & intelligence | What could go wrong? |
| D2 | Discovery & exposure management | What exists and where are we exposed? |
| D3 | Model, data & supply-chain security | Can we trust the underlying components and information? |
| D4 | Identity & authentication | Who or what is interacting with the system? |
| D5 | Authorization & policy management | What is it permitted to access and do? |
| D6 | Adversarial testing & validation | Can security boundaries be circumvented? |
| D7 | Security protection & enforcement | Are assets and actions adequately protected? |
| D8 | Continuous assurance | Can we demonstrate control effectiveness? |
| D9 | Compounding intelligence | How can observations improve future security? |

```mermaid
flowchart TD
 D1[Threat research and intelligence] --> D2[Discovery and exposure management]
 D2 --> D3[Model, data and supply-chain security]
 D3 --> D4[Identity and authentication]
 D4 --> D5[Authorization and policy management]
 D5 --> D6[Adversarial testing and validation]
 D6 --> D7[Security protection and enforcement]
 D7 --> D8[Continuous assurance]
 D8 --> D9[Compounding intelligence]
 D9 -.-> D1
 D9 -.-> D2
 D9 -.-> D3
 D9 -.-> D4
 D9 -.-> D5
 D9 -.-> D6
 D9 -.-> D7
```

The flywheel is a functional operating model, not a literal runtime call sequence.

## Getting started

1. Define your AI system, its trust boundaries and risk context.
2. Identify applicable application contexts and operating modes.
3. Evaluate the nine domains with the [assessment worksheet](templates/assessment.csv).
4. Document evidence, unverified capabilities and gaps; prioritize remediation by risk.
5. Retest controls and incorporate lessons into the flywheel.

Read the [domain definitions](docs/domains.md), [example scenarios](examples/scenarios.md), and [contribution guidelines](CONTRIBUTING.md).

## Status and feedback

This is a proposed reference framework for community review, not an assertion of completeness or standards conformance. Contributions that expose gaps, clarify boundaries, provide evidence or improve interoperability are welcome. No vendor endorsements or comparative rankings are implied.

## License

Documentation license pending maintainer selection. Public availability alone does not grant redistribution rights.
