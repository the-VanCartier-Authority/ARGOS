# ARGOS

**Autonomous Repository-level Software Repair Agent**

ARGOS is an autonomous software-engineering agent that repairs real Python
bugs in a repository. It runs locally and offline inside the competition
sandbox, driven by a single large language model that inspects the repository,
reproduces the reported failure, edits the code, verifies the fix with tests,
and submits the resulting patch.

> **Correction notice.** An earlier version of this repository's README
> described ARGOS as "combining code graphs, semantic retrieval, automated
> debugging, and patch validation". That description does **not** match the
> agent actually submitted to the competition. The submitted configuration
> used **no code-graph tools, no semantic retrieval, and no sub-agents**.
> This README describes the agent as it was actually evaluated. See
> [Evaluated architecture](#evaluated-architecture) and
> [docs/architecture/ARCHITECTURE.md](docs/architecture/ARCHITECTURE.md).

## Competition

| Field | Value |
|---|---|
| Competition | Google Gemma 4 Developer Agent Competition |
| Platform | Kaggle |
| Organization | The Van Cartier Authority |
| Development | Human-directed, AI-assisted |
| Status | Competition closed 2 December 2026 |
| Final selected submissions | ARGOS v1.0 and v1.1 |

## Evaluated architecture

The submitted agent is a single Google ADK `LlmAgent` (`argos_core`), with no
sub-agents. It is powered by **Gemma 4 31B QAT** (checkpoint
`google/gemma-4-31B-it-qat-w4a16-ct`), served in the evaluation sandbox.

It uses five of the nine official harness tools:

- `run_command` — run shell commands; also the only way the agent inspects
  repository code, via `grep`/`sed`.
- `edit_file` — apply a targeted edit to an existing file.
- `write_file` — create a new file.
- `get_status` — read the agent's current working state.
- `submit_patch` — submit the final patch for scoring.

The agent follows an explicit workflow, defined in its instruction:

**OBSERVE → REPRODUCE → EDIT → VERIFY → SUBMIT**

- **OBSERVE** — inspect the repository (at most 4 inspections before running
  any behavior).
- **REPRODUCE** — reproduce the failure first (behavioral reproduction), using
  an existing test or an experiment with an assertion, before editing anything.
- **EDIT** — edit only after a reproduction, or after an inspected failed path.
- **VERIFY** — re-run the same check that reproduced the failure, plus a
  regression check.
- **SUBMIT** — submit the patch only after verification.

The submitted configuration explicitly did **not** use:

- code-graph tools (`get_code_neighbors`, `search_similar_code`,
  `get_code_subgraph` — absent from the audited submission packages),
- semantic retrieval of any kind,
- sub-agents,
- a `read_file` tool — repository inspection is done exclusively with
  `grep`/`sed` through `run_command`.

Each submission is a declarative YAML-only package (`agent.yaml` plus
`eval_config.yaml`); no agent Python code runs on the host. Full detail:
[docs/architecture/ARCHITECTURE.md](docs/architecture/ARCHITECTURE.md).

## Competition outcome

| Metric | Value |
|---|---|
| Best public score | **0.17** (v1.0) |
| Final private score | **0.13** |
| Private leaderboard position | **4,005 / 7,142** |
| Final submissions | v1.0 and v1.1 |

No prize was awarded. The best public score (0.17, v1.0) and the final
private score (0.13) are the measured results of the agent as submitted;
v1.1's private score was 0.10. The difference between v1.0 and v1.1 in public
score (−0.04, about 2–3 tasks) cannot be attributed to either version: each
configuration was evaluated only once, so ARGOS's own run-to-run variability
was never measured and no statistical test of the difference is possible.
Other participants documented variability of the same order (a byte-identical
resubmission scoring 0.12 and then 0.17), but that is external evidence, not a
measurement of ARGOS's noise. No claim is made that one version is better
than the other.

## Documentation

- [Final report](docs/competition/FINAL-REPORT.md) — full competition report:
  architecture, version history, results, findings, and evidence.
- [Architecture](docs/architecture/ARCHITECTURE.md) — how the submitted agent
  is actually built.
- [Version history](docs/experiments/VERSION-HISTORY.md) — what changed in
  each submission, and what each change measured.
- [Findings](docs/experiments/FINDINGS.md) — lessons and conclusions drawn
  from the measured results.
- [Evidence](docs/evidence/EVIDENCE.md) — sources, scores, and verification
  records.
- [Roadmap](docs/governance/ROADMAP.md) — what happens next with this project.

## Project status

The competition is complete. This repository documents the agent as it was
evaluated, its decisions, its results, and its lessons. It does **not** claim
capabilities that were not demonstrated as part of the submitted agent.

The repository contains the Apache License 2.0 text (`LICENSE`).
