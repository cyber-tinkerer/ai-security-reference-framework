# Use AISuRF with your preferred AI assistant

No framework training required. Describe your security challenge in plain language.

## Start here

Copy the prompt below into an AI assistant that can read public GitHub pages. If it cannot access the repository, provide the skill and reference files as context where your platform permits. Do not upload confidential information without organizational approval.

```text
Apply AISuRF (AI Security Reference Framework) to my question.
Read https://github.com/cyber-tinkerer/ai-security-reference-framework/blob/main/skills/aisurf/SKILL.md and its two linked reference files before answering.
Use the nine domains, six contexts and six operating modes internally.
Ask only essential questions; give prioritized actions and evidence requirements.
Distinguish verified facts, documented claims, assumptions and unknowns.
Do not invent capabilities, sources, maturity scores or test results.
If you cannot read the files, tell me rather than pretending you did.
My question: [describe your challenge]
```

Examples: compare Noma, Zenity and Straiker; secure a coding agent; assess a RAG application; validate refund authorization.

## Skill source

[SKILL.md](skills/aisurf/SKILL.md) and its [framework](skills/aisurf/references/framework.md) and [workflow](skills/aisurf/references/workflows.md) references form the portable draft. [Provider compatibility and pilot setup](docs/provider-compatibility.md) describes documented ChatGPT, Claude and Gemini routes; native installation remains untested. The prompt is a generic starting point, not a verified native integration. No API key or hosted service is required for the prompt itself; assistant access and features vary.

License selection remains pending. Public source availability does not grant redistribution rights. No installable release packages are being distributed yet.
