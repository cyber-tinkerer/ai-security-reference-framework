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

See [functional domains](domains.md) and [scenarios](../examples/scenarios.md).
