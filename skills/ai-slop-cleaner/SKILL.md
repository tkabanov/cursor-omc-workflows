---
name: ai-slop-cleaner
description: Regression-safe cleanup of AI-generated slop — plan first, delete-first, optional reviewer-only mode via --review
disable-model-invocation: false
---

# AI Slop Cleaner (cursor-omc-workflows)

Clean AI-generated code that works but is noisy: duplication, dead code, needless abstraction, weak tests, or generic UI. **Preserve behavior** unless the user asked for behavior changes.

## When to use

- User says `deslop`, `anti-slop`, or asks to clean up sloppy AI output
- Follow-up work left duplicates, dead code, or weak coverage
- User passes `--review` for a **reviewer-only** pass after a writer pass

## When not to use

- Primary goal is a new feature, not cleanup
- Behavior is unclear and tests cannot protect it
- User wants a broad redesign rather than a bounded cleanup

## Posture

- Write a **cleanup plan** before editing.
- Prefer **deletion** over new abstraction.
- Lock behavior with the **narrowest** tests practical before edits.
- Keep diffs small and reversible.
- Do not add dependencies unless the user explicitly asked.

## Scoped file list

If the user names files or a change set, **stay inside that scope**. Do not expand to “the whole repo” unless asked.

## Review mode (`--review`)

1. Do **not** start by editing files.
2. Review plan, diffs, and verification evidence.
3. Flag: dead code, duplication, weak boundaries, missing tests, accidental behavior change.
4. Return a verdict and required follow-ups; a separate pass implements fixes.

## Workflow

1. State what behavior must stay the same.
2. Add or run minimal regression tests when possible.
3. Write the cleanup plan (ordered: safest deletes first).
4. Classify slop: duplication, dead code, needless abstraction, boundary leaks, missing tests, generic UI.
5. Edit; run lint/tests/typecheck available in the repo.
6. Report: files touched, what was removed, remaining risks.

## Ralph / long loops

If this runs as a post-implementation pass, keep scope to **files changed in the session** unless the user widens it.
