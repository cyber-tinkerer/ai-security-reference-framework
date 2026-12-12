# Development progress

## 2026-12-10 — operational draft 0.1.1
Baseline: a968e1f7e49ce4e6e79f01a94c1c9dde46c0c380. Inspected main, recent commits, open issues and pull requests; no open items returned. Added generic onboarding, portable skill source and canonical reference snapshot. No change to the nine domains or cube axes. No provider execution or packaging claimed.

## 2026-12-10 — provider documentation review
Reviewed official OpenAI, Anthropic, Google and Agent Skills documentation. Added compatibility guide and corrected two nonportable links in the bundled snapshot (canonical content unchanged). Five targeted structural checks passed: name, description length, skill length, reference declarations and absence of unresolved relative links in the snapshot. Native installations and cross-model execution remain untested.

## Prioritized backlog
1. Completed: dated provider documentation review and pilot instructions.
2. Completed: six scenario benchmarks and rubric, including prompt-injection and missing-evidence cases.
3. Completed: offline structural checker, native Python run and CI workflow implementation.
4. Run a behavioral pilot with the six benchmark cases and record provider access limits.
5. Prepare release packaging workflow, but withhold distribution until license selected.
6. Consider minimal machine-readable controls only if benchmarks show a need.

Open decision: publication license. No change to licensing, no external accounts or paid services.

## 2026-12-10 — benchmark draft
Added six reproducible scenario fixtures and a manual evaluation rubric with critical failure gates. Fixture checks passed: six cases, unique IDs, three criteria per case, nonempty prompts, all four workflows represented. No behavioral or external-provider execution claimed. Next: reproducible static checker and actual model pilot where available.

## 2026-12-11 — structural verification
Checker published in 2cde88a628fbcb629efc206bd300310ae4009f17. Independently reimplemented its 17 structural assertions in JavaScript against files fetched at that exact commit; all 17 passed, including four snapshot markers and parity checks, 324 unique intersections, skill metadata and references, and six benchmark fixtures. CSV identifiers were checked using comma splitting, not a full CSV parser. This is not execution of the Python checker or model behavioral validation. Main branch returned; no open issues or PRs returned. Next: execute Python checker and integrate CI subject to no-cost constraints.

## 2026-12-12 — native Python verification and CI

Reviewed and committed the development instructions in `19ce8c7`. With the checker and inputs unchanged from `b980b30`, ran these commands locally from the repository root.

| Command | Result | Exit code |
|---|---|---|
| `python3 --version` | Python 3.12.14 | 0 |
| `python3 tests/check_consistency.py` | 17 passed, 0 failed | 0 |

The checks covered eight snapshot assertions, all 324 unique cube intersections, five skill metadata and reference assertions, and three checks of the six benchmark fixtures across four workflows. This run provides structural evidence only. No model responses or independent assessments were evaluated.

Added GitHub Actions for pushes to main, pull requests targeting main and manual dispatch. Verified the [checkout settings](https://github.com/actions/checkout/tree/3d3c42e5aac5ba805825da76410c181273ba90b1) and [standard public repository runner](https://docs.github.com/en/actions/reference/runners/github-hosted-runners). Hosted results are tracked separately in the pull request checks.

## 2026-12-12 — paired behavioral pilot infrastructure

Confirmed PR #1 merged at `6e72df2` and its main workflow succeeded. Local Python
3.12.14 ran `python3 tests/check_consistency.py` on that revision and on
`57fecdc` (17/17 each, exit 0). On the latter revision,
`python3 -B -m unittest discover -s tests -p "test_pilot.py" -v` passed 9/9
(exit 0), including critical overrides, missing evidence and invalid scores.
An offline CLI smoke test with D set to a fresh temporary directory ran
`python3 tests/pilot.py prepare "$D/trial" --trial 1 --provider unavailable --model unavailable --settings offline --limitations 'CLI smoke test only'`
(exit 0) and `python3 tests/pilot.py report "$D/trial"` (expected exit 2).
All six baseline and six assisted slots were NOT RUN.

No authorized no-cost model interface with independent fresh sessions was
identified. No inference, behavioral scores or independent validation occurred.
Next, follow the [manual collection protocol](../tests/README.md#paired-pilot-offline-python-39)
and obtain blinded review for paired responses.
