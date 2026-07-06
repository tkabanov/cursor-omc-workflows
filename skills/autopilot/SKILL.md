---
name: autopilot
description: Phased autonomous delivery — spec, plan, parallel execution, QA loop, multi-perspective review — using cursor-omc-workflows artifact paths
disable-model-invocation: false
---

# Autopilot (cursor-omc-workflows)

End-to-end execution from a product idea to working code **inside Cursor**, using phased gates. This is a **disciplined checklist**, not a separate runtime.

## When to use

- User wants full pipeline: requirements → design → implementation → QA → review
- Triggers like “autopilot”, “build me …”, “create …”, “I want a …”
- User accepts multi-phase work and explicit artifacts on disk

## When not to use

- Vague discovery only → **`deep-interview`** or **`plan`**
- Single surgical fix → **`ralph`** or a single `generalPurpose` Task
- User only wants explanation → answer directly

## Artifacts (write to repo)

| Phase | Output |
|-------|--------|
| 0 Expansion | `cursor-omc-workflows/plans/autopilot-spec.md` |
| 1 Planning | `cursor-omc-workflows/plans/autopilot-impl.md` |
| 2 Execution | implementation in source tree; optional `cursor-omc-workflows/state/prd.json` if you align with ralph |
| 3 QA | notes in chat + fix commits |
| 4 Validation | review notes (can append to `cursor-omc-workflows/plans/autopilot-impl.md` or separate `cursor-omc-workflows/plans/autopilot-review.md`) |
| Guard | `cursor-omc-workflows/state/autopilot-state.json` (continuation hook) |

If a **consensus plan** already exists at `cursor-omc-workflows/plans/ralplan-*.md` or `cursor-omc-workflows/plans/consensus-*.md`, skip Phase 0–1 and start execution from that plan.

If a **deep-interview spec** exists at `cursor-omc-workflows/specs/deep-interview-*.md`, use it as Phase 0 input and still produce `autopilot-spec.md` as a concise bridge if helpful.

## State file (continuation hook)

At **start**, write `cursor-omc-workflows/state/autopilot-state.json`:

```json
{
  "active": true,
  "mode": "autopilot",
  "phase": 0,
  "max_phase": 5,
  "started_at": "<ISO8601 UTC>",
  "last_checked_at": "<ISO8601 UTC>",
  "iteration": 0,
  "max_iterations": 30,
  "prompt": "<original user request>"
}
```

Increment `phase` when each phase completes (0=Expansion … 5=Cleanup). Set `active: false` on Phase 5 or when user cancels.

Schema: `cursor-omc-workflows/state/autopilot-state.example.json`. Requires `--with-hooks` install for auto-continuation.

## Phases

**Phase 0 — Expansion**

- `explore` Task if the repo is brownfield.
- `generalPurpose` Tasks for analyst/architect-style passes (label them explicitly in prompts).
- Write `cursor-omc-workflows/plans/autopilot-spec.md` with requirements, non-goals, constraints.

**Phase 1 — Planning**

- Architect/planner pass → `cursor-omc-workflows/plans/autopilot-impl.md` with steps, risks, verification.
- Optional critic pass in a **separate** Task (same file or review section).

**Phase 2 — Execution**

- Prefer **`ralph`** or **`ultrawork`** skill for the implementation loop when work is large.
- Parallelize independent items.

**Phase 3 — QA**

- Run build/lint/tests available; repeat up to **5** cycles.
- If the **same** failure repeats **3** times, stop and explain the blocker.

**Phase 4 — Validation**

- Parallel review Tasks: architecture completeness, security, code quality (all `generalPurpose` with clear review rubric in prompt).
- On rejection, fix and re-run targeted checks.

**Phase 5 — Cleanup**

- Remove scratch state under `cursor-omc-workflows/state/` used only for this run (optional JSON you created).
- Run **`cancel`** skill if you tracked mode state in JSON.

## Stop conditions

- User says stop / cancel / abort → **`cancel`**
- QA or validation stuck on repeating failures → stop with diagnosis
- Spec unusably vague → offer **`deep-interview`** before more coding

## Differences from full OMC

- No `companyContext` MCP stub, no `omc ask`, no `/team` tmux. External advisors are manual if needed.
