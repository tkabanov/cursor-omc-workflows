# Contributing

## Scope

This repository distributes a reusable Cursor setup. Keep it focused on:

- `rules/`
- `skills/`
- `cursor-omc-workflows/` artifact template
- installation and release tooling
- documentation for installation and daily usage

## When making changes

1. Keep docs and packaged files in sync.
2. Preserve the contract that skills refer to artifact paths under `cursor-omc-workflows/` in the target project.
3. Avoid adding dependencies unless they clearly improve distribution or maintenance.

## Before opening a PR

Run these checks from the repository root:

```bash
./install-project.sh /tmp/cursor-omc-workflows-smoke-test
./scripts/build-archive.sh
```

Then verify:

- rules were copied into `.cursor/rules/`
- skills were copied into `.cursor/skills/`
- `cursor-omc-workflows/` artifact folders exist in the target project
- the archive was created under `dist/`

## Release notes

If a change affects installation, skill behavior, or project structure, update:

- `README.md`
- `INSTALL.md`
- `USAGE.md`
