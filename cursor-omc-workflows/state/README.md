# Workflow state

Active workflow files live here. Skills write them; the optional **continuation hook** (`persistent-mode.py`) reads them on each agent turn to decide whether to auto-continue.

## State files

| File | Written by | Purpose |
|------|------------|---------|
| `ralph-state.json` | `@ralph` | Ralph loop guard |
| `autopilot-state.json` | `@autopilot` | Autopilot phase tracker |
| `ultrawork-state.json` | `@ultrawork` | Ultrawork parallel session guard |
| `prd.json` | `@ralph` | User stories and `passes` flags |
| `progress.txt` | `@ralph` | Human-readable iteration log |

See `*.example.json` for schemas. Copy and rename when bootstrapping manually.

## Continuation hook behavior

When installed with `./install-project.sh … --with-hooks`:

1. Agent finishes a turn → Cursor fires the `stop` hook.
2. Hook reads `*-state.json` where `active: true`.
3. If work is incomplete and state is fresh (< 2h), hook returns `followup_message` → Cursor submits the next prompt automatically.
4. When ralph stories all have `passes: true`, or autopilot reaches `max_phase`, hook sets `active: false` and stops.

Use `@cancel` to stop early and remove state files.

## Install hooks

```bash
./install-project.sh /path/to/project --with-hooks
```

Requires `python3` on the machine running Cursor.
