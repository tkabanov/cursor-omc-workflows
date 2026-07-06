---
name: ultrawork
description: Parallel execution protocol — independent Tasks in parallel, dependency-aware waves, long commands in terminal
disable-model-invocation: false
---

# Ultrawork (cursor-omc-workflows)

Parallel execution for **independent** work items. This is a **protocol**, not a persistence mode: it does not replace `ralph` for verified completion loops.

## When to use

- Several independent tasks can run at once
- User says `ulw` / `ultrawork` or asks for parallel speed
- You can separate “parallel-safe” work from ordering-dependent work

## When not to use

- Need guaranteed story-by-story verification → use **`ralph`**
- Full phased autopilot → use **`autopilot`**
- Single sequential task → one Task or inline work

## State file (continuation hook)

At **start**, write `cursor-omc-workflows/state/ultrawork-state.json`:

```json
{
  "active": true,
  "mode": "ultrawork",
  "complete": false,
  "pending_tasks": ["task-a", "task-b"],
  "started_at": "<ISO8601 UTC>",
  "last_checked_at": "<ISO8601 UTC>",
  "iteration": 0,
  "max_iterations": 20,
  "prompt": "<original user request>"
}
```

Update `pending_tasks` as work completes. Set `complete: true` when all parallel items are done.

Schema: `cursor-omc-workflows/state/ultrawork-state.example.json`. Requires `--with-hooks` install for auto-continuation.

## Policy

1. Ground intent (implement vs investigate vs research) before coding.
2. Gather context in parallel: `explore` Tasks for broad maps; reads for narrow facts.
3. Build a **task graph**: waves, dependencies, acceptance criteria per item.
4. **Fire independent Tasks together**; never serialize work that is parallel-safe.
5. Run long installs/builds/tests in terminal (or dedicated `shell` Task); do not block everything on one long command.
6. Summarize evidence: what changed, commands run, results.

## Task examples (Cursor)

**Parallel independent implementation** (adjust prompts to your repo):

```text
Task(subagent_type="generalPurpose", prompt="Executor pass: <task A>. Return summary + files touched + tests run.")
Task(subagent_type="generalPurpose", prompt="Executor pass: <task B>. Return summary + files touched + tests run.")
Task(subagent_type="explore", prompt="Map where <feature> is implemented; return paths + notes.")
```

**Explore + implement in parallel** when exploration does not need implementation output first.

## Tiering

Cursor Rules do not set model tiers. In each Task prompt, say how deep reasoning must be (“quick scan” vs “deep review”). Use more capable settings for architecture-heavy subtasks when the product allows.

## Verification (lightweight)

When ultrawork runs standalone: build/tests as available, no story PRD unless the user asked for one.
