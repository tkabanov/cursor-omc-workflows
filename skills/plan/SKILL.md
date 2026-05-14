---
name: plan
description: Planning skill — interview, direct, consensus (ralplan-style), or review — artifacts in cursor-omc-workflows/plans; planning must not mutate product code before explicit execution approval
disable-model-invocation: false
---

# Plan (cursor-omc-workflows)

Structured planning for software work in Cursor. **Planning does not implement**: no feature edits, commits, or implementation Tasks until the user explicitly approves execution (except reading/searching the repo).

## Modes

| Mode | Trigger | Behavior |
|------|---------|----------|
| Interview | Broad/vague ask | One focused question at a time; gather repo facts with `explore` before asking the user |
| Direct | Detailed ask or `--direct` | Produce plan immediately |
| Consensus | `--consensus` / “ralplan” | Planner → Architect → Critic loop (sequential Tasks), max 5 iterations |
| Review | `--review` | Critic reviews existing plan file |

## Outputs

- Drafts: `cursor-omc-workflows/drafts/`
- Final plans: `cursor-omc-workflows/plans/`
- Optional consensus tracker: `cursor-omc-workflows/state/ralplan-state.json` (simple JSON you maintain for resume)

### Path contract

These paths are **relative to the workspace (repository) root**, not to `.cursor/`. Installing cursor-omc-workflows only copies `rules/` and `skills/` into `.cursor/`; the **`cursor-omc-workflows/` tree must stay in the project** (as in this repo) so `cursor-omc-workflows/plans`, `cursor-omc-workflows/drafts`, and `cursor-omc-workflows/state` exist. They **do not change** when you run the install commands. If you rename or move the pack (e.g. to `tools/cursor-omc-workflows/`), update this prefix consistently in all cursor-omc-workflows skills and docs.

## Execution policy

- Ask **one** user question at a time in interview mode.
- Before asking about code facts, run **`explore`** (or quick reads).
- Consensus mode: **never** run Architect and Critic Tasks in parallel; wait for Architect output before Critic.
- Use **`--deliberate`** (or user high-risk signals: auth, migrations, prod incidents, PII) to require pre-mortem + expanded test plan sections in the plan.
- Default consensus is “short” structured deliberation; expand when deliberate.

## Consensus loop (outline)

1. Planner (`generalPurpose`) produces plan + RALPLAN-style summary: principles, decision drivers, **≥2** options with tradeoffs.
2. Architect (`generalPurpose`) reviews; include counterarguments and tensions.
3. Critic (`generalPurpose`) checks option quality, risks, testability.
4. If rejected, feed back to planner; repeat until approve or max iterations.
5. Final plan includes **ADR**: decision, drivers, alternatives, consequences, follow-ups.
6. Mark status **`pending approval`** unless user already approved execution in this turn.

## After planning

- **Do not** start implementation in the same pass unless the user clearly opts in.
- Offer next steps: attach **`ralph`** or proceed with small scoped Tasks after approval.

## Tool usage (Cursor)

- `explore` Task for codebase facts.
- `generalPurpose` Tasks for planner/architect/critic with **explicit role labels** in prompts.
- Do not reference `oh-my-claudecode:*` or OMC MCP `state_write` / `state_clear`. Optional: write `cursor-omc-workflows/state/ralplan-state.json` yourself for multi-turn continuity.

## Review mode

1. Read plan from `cursor-omc-workflows/plans/…`
2. Critic Task → APPROVED / REVISE / REJECT with specifics
