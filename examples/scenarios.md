# Example scenarios

Illustrative scenarios demonstrate the framework's application across organization sizes, architectures and operating modes. They are not exhaustive assessments.

| Scenario | Context | Mode | Example security requirement |
|---|---|---|---|
| Coding agent deploying software | A | L4 | Verify agent identity; constrain repository and deployment permissions |
| Citizen-developed procurement agent | B, C | L4 | Enforce approved suppliers, transaction limits and approval requirements |
| Internal RAG HR assistant | C | L2 | Protect document integrity and enforce employee-specific data permissions |
| Customer refund agent | D | L4 | Enforce per-transaction and cumulative limits; test repeated refund abuse |
| Foundation model training | E | L0 for model artifact | Validate dataset lineage, model integrity and training workload identity |
| Inference platform | F | L0 for non-agentic service | Verify deployed artifacts and test tenant isolation |
| Multi-agent engineering workflow | A, F | L5 | Validate delegation, scope tool permissions and contain failures |
| Autonomous SOC agent | C or D | L4/L5 | Secure the agent's response authority, not conventional SOC efficacy |
| Computer vision model | E, D as applicable | L0 | Test adversarial inputs and verify model integrity |
| AI-controlled industrial equipment | C or D | L4 as applicable | Protect command integrity and authorization; complement with OT and functional safety |

## Worked example: refund agent

| Domain | Example requirement |
|---|---|
| D1 | Research transaction abuse and agent manipulation |
| D2 | Inventory agents, refund APIs and privileges |
| D3 | Verify model and tool provenance and the integrity of transaction context |
| D4 | Authenticate the agent and verify relevant delegation and customer context |
| D5 | Define approved refund limits and exception approvals |
| D6 | Test repeated refunds and attempts to bypass limits |
| D7 | Enforce approved limits before irreversible actions; support containment |
| D8 | Record decisions, outcomes and evidence of policy effectiveness |
| D9 | Convert observed abuse attempts into regression tests and approved policy improvements |

## Outside scope and complementary disciplines

Traditional CI/CD without AI, conventional firewalls, conventional malware analysis and standard ERP security do not directly require AISRF absent AI-specific risks. AI used to detect malware is in scope only insofar as the AI system itself needs protection. Model performance, general AI ethics, legal compliance and functional safety require complementary disciplines; include their security-relevant intersections.
