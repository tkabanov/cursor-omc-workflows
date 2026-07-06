---
name: cursor-impl-cycle
description: Module map → decompose → implement cycle for Bubble IR apps (Vue frontend + optional adapter; hook-driven gates)
disable-model-invocation: false
---

# cursor-impl-cycle

Drives **scope → decompose → implement** against Bubble IR with script + reviewer gates.

## Hard constraints

- **Read-only:** paths listed in `config/project.json` → `forbidden_write_paths`
- **Write code to:** `frontend_app_dir`, `adapter_dir` (from `config/project.json`)
- **UI fidelity:** preserve Bubble layout/styles from IR `presentation` + styles slice; read `prompts/ui-fidelity-rubric.md`
- Read `prompts/implementation-constraints.md` every turn

## When to use

- User says `cursor-impl-cycle` or implement cycle
- `cursor-impl-cycle/state/cycle.json` has `active: true`
- `ir/inventory.json` exists

## Protocol

1. Read `state/cycle.json` and hook follow-up.
2. Read `state/last-brief.json`.
3. Delegate write/implement/review/triage via **Task** subagents per `config/project.json` → `subagents`.
4. Never write `*.review.json` or `*.triage.json` inline.
5. End turn for stop hook.

## Parallel wave mode

When `config/project.json` has `parallel.enabled: true`, `state/last-brief.json` is a **wave manifest** (`{ wave: true, phase, max_parallel, dispatches[] }`). Launch **all** dispatches in a single message as parallel Task subagents, wait for ALL to finish, verify each `outputs`, then end the turn. See `docs/PARALLELIZATION-PLAN.md`.

## Bootstrap

```bash
node cursor-impl-cycle/scripts/bootstrap.mjs
cd cursor-impl-cycle && npm install
# state/cycle.json: { "active": true, "phase": "scope", "gate_stage": "write" }
bash cursor-impl-cycle/install/install-hooks.sh
```

Configure paths in `cursor-impl-cycle/config/project.json`. Optional module seeds: `cursor-impl-cycle/config/provider-scope-seed.json`.
