---
name: cancel
description: Stop cursor-omc-workflows workflows and remove local state files under cursor-omc-workflows/state (no OMC MCP).
disable-model-invocation: false
---

# Cancel (cursor-omc-workflows)

Use this skill when the user wants to **exit** a long-running workflow (ralph, plan consensus, autopilot phases, deep-interview) or clean up stale state.

## What this pack uses state for

cursor-omc-workflows stores optional JSON/text under **`cursor-omc-workflows/state/`** (and plans under `cursor-omc-workflows/plans/`). There is **no** `state_clear` MCP tool here.

## Steps

1. Confirm the user wants to stop or reset (unless they already said cancel / stop / abort).
2. Delete or truncate these files if they exist (adjust names to what was actually created in the session):
   - `cursor-omc-workflows/state/ralph-state.json`
   - `cursor-omc-workflows/state/autopilot-state.json`
   - `cursor-omc-workflows/state/ultrawork-state.json`
   - `cursor-omc-workflows/state/prd.json`
   - `cursor-omc-workflows/state/progress.txt`
   - `cursor-omc-workflows/state/ralph-session.json` (if you introduced a session tracker)
   - `cursor-omc-workflows/state/ralplan-state.json` (if used during consensus planning)
   - `cursor-omc-workflows/state/deep-interview.json` (if used for interview resume)
   - Any other `cursor-omc-workflows/state/*.json` clearly tied to the active workflow
3. Tell the user:
   - Local artifacts may remain in `cursor-omc-workflows/plans/`, `cursor-omc-workflows/specs/`, `cursor-omc-workflows/drafts/` — remove manually if they want a full reset.
   - With hooks installed, deleting `*-state.json` stops the continuation hook from auto-submitting follow-ups.
   - **Cursor** has no global “mode” flag; stopping means you stop following the prior skill loop in chat.

## Force

If the user says `--force` or `--all`, also offer to list and optionally delete drafts in `cursor-omc-workflows/drafts/` and scratch files in `cursor-omc-workflows/state/` only (never delete source code).

## Not covered

- Full oh-my-claudecode team shutdown, MCP deferred tools, or tmux worker cleanup. Use main OMC in Claude Code when you need that.
- The local continuation hook (`persistent-mode.py`) stops when `*-state.json` is removed or `active` is false — no separate cancel signal file.
