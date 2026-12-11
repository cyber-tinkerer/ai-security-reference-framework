# Development progress

## 2026-12-10 — operational draft 0.1.1
Baseline: a968e1f7e49ce4e6e79f01a94c1c9dde46c0c380. Inspected main, recent commits, open issues and pull requests; no open items returned. Added generic onboarding, portable skill source and canonical reference snapshot. No change to the nine domains or cube axes. No provider execution or packaging claimed.

## 2026-12-10 — provider documentation review
Reviewed official OpenAI, Anthropic, Google and Agent Skills documentation. Added compatibility guide and corrected two nonportable links in the bundled snapshot (canonical content unchanged). Five targeted structural checks passed: name, description length, skill length, reference declarations and absence of unresolved relative links in the snapshot. Native installations and cross-model execution remain untested.

## Prioritized backlog
1. Completed: dated provider documentation review and pilot instructions.
2. Completed: six scenario benchmarks and rubric, including prompt-injection and missing-evidence cases.
3. Add reproducible static checks for snapshot drift, links, frontmatter and benchmark structure.
4. Run available tests; record actual results and external-provider access limits.
5. Prepare release packaging workflow, but withhold distribution until license selected.
6. Consider minimal machine-readable controls only if benchmarks show a need.

Open decision: publication license. No change to licensing, no external accounts or paid services.

## 2026-12-10 — benchmark draft
Added six reproducible scenario fixtures and a manual evaluation rubric with critical failure gates. Fixture checks passed: six cases, unique IDs, three criteria per case, nonempty prompts, all four workflows represented. No behavioral or external-provider execution claimed. Next: reproducible static checker and actual model pilot where available.
