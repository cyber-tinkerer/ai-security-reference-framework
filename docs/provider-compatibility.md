# Provider compatibility — documentation review, 2026-12-10

Start with the [universal prompt](../USE-AISURF.md). Native installation is optional. These are documented routes, not tested AISuRF integrations. Release archives and public redistribution remain pending license approval.

| Platform | Documented route | Availability caveat |
|---|---|---|
| ChatGPT | Plugins directory, Skills tab, Add, upload | Eligible Business, Enterprise, Healthcare and Edu workspaces; administrator settings apply. Personal accounts should use the universal prompt unless their product explicitly supports a suitable route. |
| Claude | Upload a ZIP containing the aisurf skill folder | Code execution/file creation must be enabled; organization policy may restrict uploads. |
| Gemini | Create a custom Gem with instructions and knowledge files | Account and feature availability apply; not a native Agent Skills installation. |

## Maintainer pilot instructions (not a public package release)

- ChatGPT: in an eligible workspace open Plugins, then Skills; use the upload option and follow the current format requirements. Do not assume a Claude ZIP is accepted. Review the skill and confirm installation before testing.
- Claude: archive the aisurf directory with SKILL.md and references intact. In the current Plugins interface use Add > Upload plugin; the older Customize > Skills interface has a custom skill upload option. Enable the required capabilities only if approved.
- Gemini: in the web app create a Gem named AISuRF. Use the instructions from SKILL.md (excluding YAML metadata), attach framework.md and workflows.md as knowledge, and keep knowledge citations enabled. Save and test. If file references are not resolved, explicitly instruct the Gem to consult the attached files.
- All platforms: use a fresh conversation and ask for the framework version and nine-domain coverage note, then try a benchmark. If files cannot be read, stop claiming full coverage. Never upload confidential production data for a pilot.

## Official sources

Reviewed 2026-12-10:
- [OpenAI: Skills in ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)
- [Anthropic: Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)
- [Google: Use Gems](https://support.google.com/gemini/answer/15146780)
- [Agent Skills specification](https://agentskills.io/specification)

No provider account changes, native installations or model execution were performed. Recheck documentation before release.
