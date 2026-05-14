---
name: deep-interview
description: Socratic requirements interview — one question at a time, clarity scoring, spec written to cursor-omc-workflows/specs; no code mutations until explicit execution approval
disable-model-invocation: false
---

# Deep interview (cursor-omc-workflows)

Replace vague intent with a **clear spec** before implementation. This is a **gated** workflow: ask → score ambiguity → write spec → hand off to **`plan`** or **`ralph`** only after explicit approval.

## When to use

- Idea is vague; user wants “don’t assume” / “ask me everything”
- Complex brownfield change where wrong assumptions are costly

## When not to use

- User gave exact files, API, and acceptance tests → execute or use **`ralph`**
- Pure brainstorming without commitment → answer conversationally or use **`plan`** light mode

## Artifacts

| Path | Purpose |
|------|---------|
| `cursor-omc-workflows/specs/deep-interview-{slug}.md` | Final spec (required) |
| `cursor-omc-workflows/state/deep-interview.json` | Optional resume metadata (you maintain) |

Slug: short kebab-case from topic (e.g. `auth-rate-limit`).

## Policy

1. **One question per message** to the user (no batches).
2. Before asking about repo facts, run **`explore`** or targeted reads; cite paths when asking brownfield questions.
3. Track ambiguity **explicitly** after each answer (simple 0–1 score per dimension is enough for cursor-omc-workflows: scope, users, data, security, UX, rollout, success metrics).
4. Continue until overall ambiguity is below **0.2** (tunable) **or** user accepts “good enough” with documented risks.
5. **No** implementation edits, commits, or implementation Tasks until the user clearly approves execution.

## Depth

User can pass `--quick`, `--standard`, or `--deep` in text:

- quick: fewer dimensions, stop sooner with risk callouts
- standard: default
- deep: more rounds on security/data/rollout

## Phases (condensed)

1. Parse idea; detect greenfield vs brownfield (`explore` for brownfield).
2. If context is huge, summarize to a prompt-safe outline first; base questions on the summary.
3. Loop: weakest dimension → one question → update scores.
4. When threshold met: write `cursor-omc-workflows/specs/deep-interview-{slug}.md` with requirements, non-goals, acceptance tests, open questions (if any marked explicit).
5. Hand off: recommend **`plan --direct`** or **`ralph`** with the spec path; do not start coding without approval.

## Autoresearch / OMC-only features

Full OMC `autoresearch` and MCP bridges are **out of scope** for cursor-omc-workflows. If the user needs long-running research loops, handle manually or use main OMC in Claude Code.

## Differences from full OMC deep-interview

- No `state_write(mode="deep-interview")`; use optional `cursor-omc-workflows/state/deep-interview.json` if you need resume fields.
- No automatic pipeline to `omc-plan`; use **`plan`** skill next.
