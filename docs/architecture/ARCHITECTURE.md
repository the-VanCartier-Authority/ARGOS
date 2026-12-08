# ARGOS Architecture

This document describes the agent **as it was actually submitted and
evaluated** in the Google Gemma 4 Developer Agent Competition (Kaggle).
It describes only the submitted configuration. Capabilities that were
considered but not implemented are not part of this architecture and are
listed under [What is not part of the submitted architecture](#what-is-not-part-of-the-submitted-architecture).

## Overview

ARGOS is a single-agent, YAML-declared autonomous software-repair agent.
There is no agent Python code in the submission: each submission package is
exactly two files, `agent.yaml` and `eval_config.yaml`, executed by the
competition harness. The agent repairs real Python bugs in a repository by
inspecting the code, reproducing the failure, editing the code, verifying the
fix with tests, and submitting the patch.

```
Gemma 4 31B QAT (reasoning engine)
        │
        ▼
ARGOS · Google ADK LlmAgent "argos_core" (orchestration)
        │
        ▼
5 official harness tools: run_command · edit_file · write_file ·
get_status · submit_patch
        │
        ▼
OBSERVE → REPRODUCE → EDIT → VERIFY → SUBMIT
        │
        ▼
Patch scored against the official tests (hermetic pytest)
```

A diagram of this architecture is in
[`../../assets/argos-architecture.svg`](../../assets/argos-architecture.svg).

## Model

| Field | Value |
|---|---|
| Model (v1.0, v1.1, v1.2) | `gemma-4-31b-it-qat-w4a16-ct` — Gemma 4 31B, QAT, 4-bit weights, 16-bit activations |
| Model (v0.8, v0.9) | `gemma-4-12b-it-qat-w4a16-ct` — Gemma 4 12B QAT |
| Serving | vLLM on 4× NVIDIA L4 in the evaluation sandbox (`tensor_parallel_size=4`, `max_model_len=32768`) |
| Effective context | 32K tokens (harness cap — not the model's nominal 256K window) |

One base model per submission; the competition rules require all agents and
sub-agents to use the same model variant. ARGOS has no sub-agents, so the
single model is the whole reasoning engine.

### Generation configuration

Identical in v0.8, v0.9, v1.0, and v1.1 (verified in the audited
`agent.yaml` files):

| Parameter | Value |
|---|---|
| `temperature` | 0.2 |
| `top_p` | 0.95 |
| `max_output_tokens` | 2048 (4096 in v1.2) |
| `thinking_budget` | 1024 (2048 in v1.2) |
| `include_thoughts` | true |

Reasoning tokens count inside `max_output_tokens`, so with 2048 output
tokens and a thinking budget of 1024, reasoning consumed half of the output
budget in v0.8–v1.1.

## Orchestration: Google ADK LlmAgent

| Field | Value |
|---|---|
| Agent class | `LlmAgent` (Google ADK) |
| Agent name | `argos_core` |
| Output key | `repair_summary` |
| Sub-agents | None |
| Configuration | Declarative YAML only (`agent.yaml`); no `agent.py`, no dynamic imports, no agent Python code running on the host |

The instruction in `agent.yaml` is the agent's entire behavior: it defines
the workflow, the budgets for inspection and tool calls, and the rules for
what counts as a valid reproduction and a valid edit. The harness packages
used were identical across the audited versions: `adk-submission` 0.2.13,
`google-adk` 1.36.1, `google-genai` 2.11.0, `swegemma` 0.2.11,
`adk-eval-core` 0.1.0, Python 3.12.13.

## Tools

ARGOS uses five of the nine official harness tools, identical in all five
submitted versions:

| Tool | What it does |
|---|---|
| `run_command` | Runs a shell command in the sandbox. This is also the agent's only way to inspect repository code: it locates code with `grep`/`sed`. |
| `edit_file` | Applies a targeted edit to an existing file. |
| `write_file` | Creates a new file. |
| `get_status` | Reads the agent's current working state. |
| `submit_patch` | Submits the final patch for scoring. |

Tools the submitted agent does **not** use: `read_file`,
`get_code_neighbors`, `search_similar_code`, `get_code_subgraph`. Code
location is done exclusively with `grep`/`sed` through `run_command` —
there is no semantic retrieval and no code-graph traversal in the submitted
agent.

## Workflow: OBSERVE → REPRODUCE → EDIT → VERIFY → SUBMIT

From v0.9 onward the instruction defines this explicit five-step workflow.
Each step is a rule the agent must follow, not a separate component.

### 1. OBSERVE

Inspect the repository to understand the reported failure and locate the
relevant code, using `grep`/`sed` via `run_command`. At most 4 inspections
before running any behavior.

### 2. REPRODUCE (mandatory)

Reproduce the failure **before editing anything**. The reproduction is
behavioral: an existing test, or an experiment with an assertion that fails
for the reported reason. Reproduction scripts live in `/tmp`, never in
`/workspace`, where they would contaminate the diff. The agent also probes
an adjacent case to check the scope of the failure.

v1.1 adds the RED-GREEN HANDOFF rule: treat `run_command` output as
structured evidence. A `CommandError` with `exit_code=1` and a real failed
assertion can be the expected RED, not an infrastructure failure. After a
RED, the next call must edit that path. An edit only counts as valid with
`status="ok"` and a non-empty diff. After editing, re-run the same check and
call it GREEN only if it runs and passes. The check itself must never be
weakened, and failures must never be hidden behind a pipeline.

### 3. EDIT

Edit only after a reproduction, or after an inspected failed path. At most
2 additional inspections during this step. Edits are applied with
`edit_file`; new files (if any) with `write_file`.

### 4. VERIFY

Verify with the **same check that reproduced the failure**, plus a
regression check. A fix is not accepted on the basis of the edit alone —
the reproduction check must now pass (GREEN), and the regression check must
not fail.

### 5. SUBMIT

Submit the patch with `submit_patch`. The instruction reserves tool calls
for this: at least 12 of the 20 available calls are reserved for
reproduction, editing, and verification, so submission never consumes the
budget needed to validate the fix.

## Configuration limits

| Limit | Value |
|---|---|
| Effective context | 32K tokens (harness cap) |
| `max_tool_calls` | 20 per task |
| `max_time_minutes` | 5 per task |
| `max_turns` | 50 per task |
| Total execution budget | 12 hours for ~120 tasks (public and private halves together), including sandbox setup and vLLM server startup — about 6 minutes per task in sequence |

The evaluation configuration (`eval_config.yaml`) is identical across the
four audited versions (v0.8–v1.1). With 20 calls and 5 minutes per task, the
worst sequential case (~120 tasks × 5 min = 10 h) fits inside the 12-hour
total budget — which is why the agent was kept on a tight configuration:
any improvement that lengthened sessions risked the submission scoring
nothing at all (participants report that exceeding the limit fails the whole submission; the official overview does not establish the exact consequence).

## Pre-submission verification

Before each submission, the package was verified with a CPU-only preflight
(`gpu: false`, `inference: false`, no network, no model calls). The v1.1
preflight ran in 1 minute 11 seconds with result PASS, and additionally
exercised real harness tools on a synthetic fixture (not competition
tasks): 4 tool calls, 0 model calls, covering the RED → edit → GREEN case,
a failed edit not counted as a valid edit, and a setup error distinguished
from a RED reproduction. Preflights contain no real agent trajectories from
the competition, so they cannot reconstruct at which step each task was
lost.

## What is not part of the submitted architecture

The following were **not** used in the submitted agent, and must not be
described as part of it:

- **Code-graph tools** — `get_code_neighbors`, `search_similar_code`, and
  `get_code_subgraph` are absent from the audited submission packages.
- **Semantic retrieval** — no embedding-based or semantic search of the
  repository; location is lexical only (`grep`/`sed`).
- **Sub-agents** — a single `LlmAgent`; no delegation, no multi-agent
  orchestration.
- **`read_file`** — not used; all code inspection goes through `run_command`.
- **Agent-side Python code** — the submission is declarative YAML only; no
  `agent.py`, no dynamic imports, no custom tooling code.
- **Automated debugging beyond the workflow above** — there is no separate
  debugger component; "debugging" in ARGOS is the REPRODUCE → EDIT →
  VERIFY loop driven by the model's instruction.
- **External services** — the agent runs locally and offline inside the
  sandbox; no network calls, no external APIs.

## Version notes

- v0.8 and v0.9 used Gemma 4 12B QAT; v1.0, v1.1, and v1.2 used Gemma 4
  31B QAT. The only change from v0.9 to v1.0 was the model (12B → 31B)
  with a byte-identical instruction.
- v1.0 to v1.1 added only the RED-GREEN HANDOFF paragraph to the
  instruction; nothing else changed.
- v1.1 to v1.2 changed only configuration (`thinking_budget` 1024 → 2048,
  `max_output_tokens` 2048 → 4096); instruction, model, tools, and
  evaluation were identical.

Full version history and measured results:
[`../experiments/VERSION-HISTORY.md`](../experiments/VERSION-HISTORY.md).
