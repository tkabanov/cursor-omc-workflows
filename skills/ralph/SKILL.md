---
name: ralph
description: PRD-driven loop until acceptance criteria are met — prd.json + progress under cursor-omc-workflows/state; parallel Tasks; mandatory review and optional deslop
disable-model-invocation: false
---

# Ralph (cursor-omc-workflows)

Persistence loop: break work into **user stories** in `prd.json`, implement with **parallel** Tasks where safe, verify against **specific** acceptance criteria, then exit cleanly with **`cancel`**.

## When to use

- User says `ralph`, “don’t stop”, “must complete”, or needs verified completion
- Task spans multiple iterations; needs explicit criteria

## When not to use

- One-shot small fix → single Task
- Open-ended ideation only → **`plan`** or **`deep-interview`**
- Fully autonomous product build from scratch → **`autopilot`**

## Files

| File | Purpose |
|------|---------|
| `cursor-omc-workflows/state/prd.json` | Stories, criteria, `passes` flags |
| `cursor-omc-workflows/state/progress.txt` | Short log of iterations and learnings |

If you need multiple concurrent Ralph tracks, use suffixed files (e.g. `prd.topic.json`) and note the active path in chat.

## PRD rules

1. On first iteration, ensure `prd.json` exists. Replace generic criteria (“done”, “works”) with **testable** statements tied to this task.
2. Each story: id, title, acceptanceCriteria[], `passes: false` until verified.
3. Work story-by-story; do not mark `passes: true` without evidence (commands run, outputs referenced).

## Execution policy

- Run independent `generalPurpose` / `explore` Tasks in **parallel** when safe.
- Long commands: terminal or `shell` Task; report exit code and relevant output.
- Optional reviewer flag in user text:
  - `--critic=architect` (default mindset: architecture-heavy review)
  - `--critic=critic` (gap-hunting review)
  - `--no-deslop` — skip post-approval **`ai-slop-cleaner`** pass

## Loop (outline)

1. **Refine PRD** if scaffold is generic.
2. **Pick next** story with `passes: false`.
3. **Implement** with Tasks; update `progress.txt`.
4. **Verify** criteria for that story with fresh command output.
5. **Reviewer pass** (`generalPurpose` Task): prompt must include exact criteria, changed files, related callers/callees, and “is there a materially simpler design?” when using architect-style review.
6. On approval:
   - Unless `--no-deslop`: run **`ai-slop-cleaner`** on **changed files only** (invoke that skill explicitly).
   - Re-run relevant tests/build/lint.
7. When **all** stories `passes: true` and verification + optional deslop complete → run **`cancel`** to clear `cursor-omc-workflows/state` scratch JSON you used for the loop (keep `prd.json`/`progress.txt` only if the user wants history).

## Anti-patterns

- Declaring done without citing verification output
- Sequential Tasks that could run in parallel
- Letting generic PRD criteria survive past the first iteration

## OMC parity notes

- No `state_read` / `state_write` MCP — use the filesystem paths above.
- No “boulder” stop hook — persistence is **your** discipline in chat.
- External `omc ask codex` is unavailable here; use extra `generalPurpose` review Tasks if needed.
