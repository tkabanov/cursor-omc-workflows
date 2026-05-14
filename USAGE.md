# Using cursor-omc-workflows in Cursor

This pack combines always-on rules, named skills, and a shared project artifact tree.

## Core Concepts

- `rules/` shape baseline agent behavior in every turn
- `skills/` provide named workflows such as `plan`, `ralph`, and `deep-interview`
- `cursor-omc-workflows/` stores shared workflow artifacts such as plans, specs, and scratch state

## Included Skills

- `agents-reference`
- `ai-slop-cleaner`
- `autopilot`
- `cancel`
- `deep-interview`
- `plan`
- `ralph`
- `ultrawork`

## How To Invoke A Skill

Use any of these:

1. `@plan`, `@ralph`, `@deep-interview`, and so on
2. "Follow the **plan** skill for this task"
3. Natural language that explicitly names the workflow

## Artifact Paths In The Target Project

After installation, the target project should contain:

- `cursor-omc-workflows/state/`
- `cursor-omc-workflows/plans/`
- `cursor-omc-workflows/specs/`
- `cursor-omc-workflows/drafts/`

These paths are referenced directly by the included rules and skills.

## Typical Flows

### Vague Request To Implementation

1. Run `@deep-interview`
2. Produce a spec under `cursor-omc-workflows/specs/`
3. Run `@plan`
4. After approval, execute with `@ralph` or `@ultrawork`

### Must-Finish Feature

1. Start with `@ralph`
2. Track criteria in `cursor-omc-workflows/state/prd.json`
3. Verify each story before marking it complete
4. Optionally run `@ai-slop-cleaner` on touched files

### Quick Planning Only

1. Run `@plan --direct` for a fast plan
2. Use `--consensus` when you want planner, architect, and critic passes

## Optional Hooks

Examples live in `examples/hooks/`. They are not required for normal usage.

## Cleanup

Use `@cancel` when you want to stop a long workflow and clean up state files under `cursor-omc-workflows/state/`.
