#!/usr/bin/env bash
# Optional stub for Cursor hooks (beforeSubmitPrompt).
# Copy next to your project's .cursor/hooks.json (see INSTALL.md).
#
# Pair with persistent-mode.py on the stop event for ralph/autopilot/ultrawork continuation.
#
# Contract: read JSON from stdin; write JSON to stdout.
# This stub passes input through unchanged (no-op). Extend to:
# - inject follow-up_message / additional_context (see Cursor hooks docs)
# - log prompts, block secrets, or append reminders about cursor-omc-workflows skills
#
# IMPORTANT: paths in hooks.json are resolved from the project root for project hooks.

set -euo pipefail
INPUT="$(cat)"
printf '%s' "${INPUT}"
