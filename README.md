# cursor-omc-workflows

Portable Cursor Rules and Skills for OMC-style workflows.

This repository packages a reusable, project-scoped Cursor setup that you can copy into other codebases. It is not an npm package. It is a distributable template containing:

- `rules/` for always-on Cursor Rules
- `skills/` for on-demand Cursor Skills
- `cursor-omc-workflows/` for workflow artifact folders used by the included skills
- `b2c-core/` for Bubble.io metadata → IR extraction
- `cursor-impl-cycle/` for hook-driven module map → decompose → implement cycle
- `examples/hooks/` for optional hook experiments

## Quick Start

Install into a target project:

```bash
./install-project.sh /path/to/target-project
```

Install with optional hook examples:

```bash
./install-project.sh /path/to/target-project --with-hooks
```

## What Gets Installed

- `.cursor/rules/*`
- `.cursor/skills/*`
- `cursor-omc-workflows/state/`
- `cursor-omc-workflows/plans/`
- `cursor-omc-workflows/specs/`
- `cursor-omc-workflows/drafts/`
- `b2c-core/` (optional Bubble IR extractor)
- `cursor-impl-cycle/` (optional implementation cycle pack)

## Repository Layout

```text
.
├── rules/
├── skills/
├── cursor-omc-workflows/
│   ├── state/
│   ├── plans/
│   ├── specs/
│   └── drafts/
├── b2c-core/
│   ├── src/
│   └── dist/
├── cursor-impl-cycle/
│   ├── config/
│   ├── hooks/
│   ├── prompts/
│   ├── schemas/
│   ├── scripts/
│   └── state/
├── examples/hooks/
│   ├── hooks.json.example
│   ├── before-submit-stub.sh
│   └── persistent-mode.py
├── install-project.sh
└── scripts/build-archive.sh
```

## Why `cursor-omc-workflows/` Is Included

The bundled rules and skills reference artifact paths like `cursor-omc-workflows/plans/` and `cursor-omc-workflows/state/` relative to the target project's root. Installing only `.cursor/rules` and `.cursor/skills` is not enough for the full workflow.

## Documentation

- `INSTALL.md` covers script-based and manual installation
- `USAGE.md` covers daily usage and common workflows
- `CONTRIBUTING.md` covers maintenance and release checks

## Build A Release Archive

Create a clean distributable zip:

```bash
./scripts/build-archive.sh
```

This writes `dist/cursor-omc-workflows-installable.zip`.

## Attribution

Inspired by [oh-my-claudecode](https://github.com/Yeachan-Heo/oh-my-claudecode) and adapted for Cursor workflows.

## License

MIT. See `LICENSE`.
