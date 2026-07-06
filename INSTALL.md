# Installing cursor-omc-workflows

This pack is meant to be copied into another project. A full installation includes:

- Cursor Rules in `.cursor/rules/`
- Cursor Skills in `.cursor/skills/`
- workflow artifact folders in `cursor-omc-workflows/`

## Recommended: install script

From the pack root:

```bash
./install-project.sh /path/to/target-project
```

Include optional hook examples:

```bash
./install-project.sh /path/to/target-project --with-hooks
```

## Manual installation

From the pack root:

```bash
mkdir -p /path/to/target-project/.cursor/rules
mkdir -p /path/to/target-project/.cursor/skills
mkdir -p /path/to/target-project/cursor-omc-workflows

cp -R rules/. /path/to/target-project/.cursor/rules/
cp -R skills/. /path/to/target-project/.cursor/skills/
cp -R cursor-omc-workflows/. /path/to/target-project/cursor-omc-workflows/
```

Optional hooks:

```bash
mkdir -p /path/to/target-project/.cursor/hooks
cp examples/hooks/hooks.json.example /path/to/target-project/.cursor/hooks.json
cp examples/hooks/before-submit-stub.sh /path/to/target-project/.cursor/hooks/
cp examples/hooks/persistent-mode.py /path/to/target-project/.cursor/hooks/
chmod +x /path/to/target-project/.cursor/hooks/before-submit-stub.sh
chmod +x /path/to/target-project/.cursor/hooks/persistent-mode.py
```

The continuation hook (`persistent-mode.py`) requires **python3** and auto-continues `@ralph`, `@autopilot`, and `@ultrawork` while `cursor-omc-workflows/state/*-state.json` has `"active": true`.

## Verify

1. Open the target project in Cursor.
2. Invoke a skill such as `@plan`, `@ralph`, or `@deep-interview`.
3. Confirm the project now has `.cursor/rules`, `.cursor/skills`, and `cursor-omc-workflows/`.
4. Confirm artifacts can be written under `cursor-omc-workflows/plans/` or `cursor-omc-workflows/state/`.

## Notes

- Project-scoped installation is recommended so teams share the same behavior.
- If Cursor does not pick up the new rules immediately, reload the window.
- Hooks are optional and intentionally not installed by default.
- Re-running the installer is safe for updates; files in the destination are overwritten with the packaged versions.
