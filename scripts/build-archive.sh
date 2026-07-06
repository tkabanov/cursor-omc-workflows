#!/usr/bin/env bash

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
DIST_DIR="$ROOT/dist"
ARCHIVE_NAME="cursor-omc-workflows-installable.zip"
ARCHIVE_PATH="$DIST_DIR/$ARCHIVE_NAME"
STAGE_DIR="$(mktemp -d)"
STAGE_PACK="cursor-omc-workflows"

cleanup() {
  rm -rf "$STAGE_DIR"
}

trap cleanup EXIT

mkdir -p "$DIST_DIR"
rm -f "$ARCHIVE_PATH"
mkdir -p "$STAGE_DIR/$STAGE_PACK"

cp "$ROOT/README.md" "$STAGE_DIR/$STAGE_PACK/"
cp "$ROOT/INSTALL.md" "$STAGE_DIR/$STAGE_PACK/"
cp "$ROOT/USAGE.md" "$STAGE_DIR/$STAGE_PACK/"
cp "$ROOT/LICENSE" "$STAGE_DIR/$STAGE_PACK/"
cp "$ROOT/CONTRIBUTING.md" "$STAGE_DIR/$STAGE_PACK/"
cp "$ROOT/install-project.sh" "$STAGE_DIR/$STAGE_PACK/"
cp -R "$ROOT/rules" "$STAGE_DIR/$STAGE_PACK/"
cp -R "$ROOT/skills" "$STAGE_DIR/$STAGE_PACK/"
cp -R "$ROOT/examples" "$STAGE_DIR/$STAGE_PACK/"
cp -R "$ROOT/cursor-omc-workflows" "$STAGE_DIR/$STAGE_PACK/"
cp -R "$ROOT/b2c-core" "$STAGE_DIR/$STAGE_PACK/"
cp -R "$ROOT/cursor-impl-cycle" "$STAGE_DIR/$STAGE_PACK/"

(
  cd "$STAGE_DIR"
  zip -qr "$ARCHIVE_PATH" "$STAGE_PACK"
)

echo "Built archive: $ARCHIVE_PATH"
