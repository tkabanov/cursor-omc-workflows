#!/usr/bin/env bash

set -euo pipefail

if [[ $# -lt 1 || $# -gt 2 ]]; then
  echo "Usage: $0 /path/to/target-project [--with-hooks]" >&2
  exit 1
fi

PACK_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_ROOT="$1"
WITH_HOOKS="${2:-}"

if [[ ! -d "$TARGET_ROOT" ]]; then
  echo "Target project does not exist: $TARGET_ROOT" >&2
  exit 1
fi

if [[ -n "$WITH_HOOKS" && "$WITH_HOOKS" != "--with-hooks" ]]; then
  echo "Unknown option: $WITH_HOOKS" >&2
  echo "Usage: $0 /path/to/target-project [--with-hooks]" >&2
  exit 1
fi

mkdir -p "$TARGET_ROOT/.cursor/rules"
mkdir -p "$TARGET_ROOT/.cursor/skills"
mkdir -p "$TARGET_ROOT/cursor-omc-workflows"

cp -R "$PACK_ROOT/rules/." "$TARGET_ROOT/.cursor/rules/"
cp -R "$PACK_ROOT/skills/." "$TARGET_ROOT/.cursor/skills/"
cp -R "$PACK_ROOT/cursor-omc-workflows/." "$TARGET_ROOT/cursor-omc-workflows/"
cp -R "$PACK_ROOT/b2c-core" "$TARGET_ROOT/"
cp -R "$PACK_ROOT/cursor-impl-cycle" "$TARGET_ROOT/"

if [[ "$WITH_HOOKS" == "--with-hooks" ]]; then
  mkdir -p "$TARGET_ROOT/.cursor/hooks"
  cp "$PACK_ROOT/examples/hooks/hooks.json.example" "$TARGET_ROOT/.cursor/hooks.json"
  cp "$PACK_ROOT/examples/hooks/before-submit-stub.sh" "$TARGET_ROOT/.cursor/hooks/"
  cp "$PACK_ROOT/examples/hooks/persistent-mode.py" "$TARGET_ROOT/.cursor/hooks/"
  chmod +x "$TARGET_ROOT/.cursor/hooks/before-submit-stub.sh"
  chmod +x "$TARGET_ROOT/.cursor/hooks/persistent-mode.py"
fi

echo "cursor-omc-workflows installed into: $TARGET_ROOT"
echo "- rules:   $TARGET_ROOT/.cursor/rules"
echo "- skills:  $TARGET_ROOT/.cursor/skills"
echo "- artifacts: $TARGET_ROOT/cursor-omc-workflows"
echo "- bubble extractor: $TARGET_ROOT/b2c-core"
echo "- impl cycle: $TARGET_ROOT/cursor-impl-cycle"

if [[ "$WITH_HOOKS" == "--with-hooks" ]]; then
  echo "- hooks:   $TARGET_ROOT/.cursor/hooks and .cursor/hooks.json"
fi
