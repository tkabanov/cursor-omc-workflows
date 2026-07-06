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
3. Write `cursor-omc-workflows/state/ralph-state.json` with `"active": true` (see `ralph-state.example.json`)
4. Verify each story before marking it complete
5. Optionally run `@ai-slop-cleaner` on touched files
6. With `--with-hooks`, the stop hook auto-continues until all stories pass or you run `@cancel`

### Quick Planning Only

1. Run `@plan --direct` for a fast plan
2. Use `--consensus` when you want planner, architect, and critic passes

## Optional Hooks

Examples live in `examples/hooks/`. Install with `--with-hooks`:

```bash
./install-project.sh /path/to/project --with-hooks
```

| Hook | Event | Role |
|------|-------|------|
| `before-submit-stub.sh` | `beforeSubmitPrompt` | No-op placeholder; extend for request shaping |
| `persistent-mode.py` | `stop` | Auto-continues ralph/autopilot/ultrawork while `*-state.json` is active |

State schemas: `cursor-omc-workflows/state/*.example.json` and `state/README.md`.

Hooks are optional. Without them, workflow persistence relies on agent discipline in chat.

## Cleanup

Use `@cancel` when you want to stop a long workflow and clean up state files under `cursor-omc-workflows/state/`.
