#!/usr/bin/env python3
"""Continuation hook for cursor-omc-workflows (OMC persistent-mode port for Cursor stop)."""

from __future__ import annotations

import json
import sys
from datetime import datetime, timezone
from pathlib import Path

STATE_DIR = Path("cursor-omc-workflows/state")
STALE_HOURS = 2

MODE_STATE_FILES = (
    ("ralph", "ralph-state.json"),
    ("autopilot", "autopilot-state.json"),
    ("ultrawork", "ultrawork-state.json"),
)

AUTOPILOT_PHASES = (
    "Expansion",
    "Planning",
    "Execution",
    "QA",
    "Validation",
    "Cleanup",
)


def emit(payload: dict) -> None:
    print(json.dumps(payload))


def load_json(path: Path) -> dict | None:
    if not path.is_file():
        return None
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    return data if isinstance(data, dict) else None


def write_json(path: Path, data: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")


def parse_iso(value: str) -> datetime | None:
    if not value:
        return None
    try:
        normalized = value.replace("Z", "+00:00")
        parsed = datetime.fromisoformat(normalized)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)


def is_stale(state: dict) -> bool:
    marker = state.get("last_checked_at") or state.get("started_at")
    parsed = parse_iso(marker) if isinstance(marker, str) else None
    if parsed is None:
        return True
    age = datetime.now(timezone.utc) - parsed
    return age.total_seconds() > STALE_HOURS * 3600


def iteration_exhausted(state: dict) -> bool:
    iteration = state.get("iteration", 0)
    max_iterations = state.get("max_iterations", 50)
    if not isinstance(iteration, int) or not isinstance(max_iterations, int):
        return False
    return iteration >= max_iterations


def deactivate(path: Path, state: dict) -> None:
    state["active"] = False
    state["last_checked_at"] = datetime.now(timezone.utc).isoformat()
    write_json(path, state)


def bump_iteration(path: Path, state: dict) -> None:
    state["iteration"] = int(state.get("iteration", 0)) + 1
    state["last_checked_at"] = datetime.now(timezone.utc).isoformat()
    write_json(path, state)


def ralph_followup() -> tuple[bool, str | None]:
    state_path = STATE_DIR / "ralph-state.json"
    state = load_json(state_path)
    if not state or not state.get("active") or is_stale(state) or iteration_exhausted(state):
        return False, None

    prd = load_json(STATE_DIR / "prd.json")
    if prd is None:
        bump_iteration(state_path, state)
        return True, (
            "Ralph loop active but cursor-omc-workflows/state/prd.json is missing. "
            "Create user stories with testable acceptanceCriteria, or run @cancel to stop."
        )

    stories = prd.get("stories")
    if not isinstance(stories, list) or not stories:
        bump_iteration(state_path, state)
        return True, (
            "Ralph loop active. prd.json has no stories yet — add stories with passes:false "
            "and testable acceptanceCriteria, then continue."
        )

    pending = [story for story in stories if isinstance(story, dict) and not story.get("passes")]
    if not pending:
        deactivate(state_path, state)
        return False, None

    story = pending[0]
    story_id = story.get("id", "?")
    title = story.get("title", "untitled")
    criteria = story.get("acceptanceCriteria", [])
    if isinstance(criteria, list) and criteria:
        criteria_text = "; ".join(str(item) for item in criteria[:3])
    else:
        criteria_text = "see prd.json"

    bump_iteration(state_path, state)
    return True, (
        f"Ralph loop active — continue. Next story: {story_id} ({title}). "
        f"Acceptance criteria: {criteria_text}. "
        "Verify with commands before marking passes:true. Run @cancel when finished."
    )


def autopilot_followup() -> tuple[bool, str | None]:
    state_path = STATE_DIR / "autopilot-state.json"
    state = load_json(state_path)
    if not state or not state.get("active") or is_stale(state) or iteration_exhausted(state):
        return False, None

    phase = state.get("phase", 0)
    max_phase = state.get("max_phase", 5)
    if not isinstance(phase, int) or not isinstance(max_phase, int):
        bump_iteration(state_path, state)
        return True, "Autopilot active — update autopilot-state.json with a numeric phase (0–5)."

    if phase >= max_phase:
        deactivate(state_path, state)
        return False, None

    phase_name = AUTOPILOT_PHASES[phase] if 0 <= phase < len(AUTOPILOT_PHASES) else f"Phase {phase}"
    bump_iteration(state_path, state)
    return True, (
        f"Autopilot active — continue Phase {phase} ({phase_name}). "
        "Update autopilot-state.json when the phase completes. Run @cancel to abort."
    )


def ultrawork_followup() -> tuple[bool, str | None]:
    state_path = STATE_DIR / "ultrawork-state.json"
    state = load_json(state_path)
    if not state or not state.get("active") or is_stale(state) or iteration_exhausted(state):
        return False, None

    if state.get("complete") is True:
        deactivate(state_path, state)
        return False, None

    pending = state.get("pending_tasks", [])
    if isinstance(pending, list) and pending:
        tasks = ", ".join(str(task) for task in pending[:5])
        bump_iteration(state_path, state)
        return True, (
            f"Ultrawork active — continue parallel execution. Pending: {tasks}. "
            "Set complete:true in ultrawork-state.json when all tasks are done."
        )

    bump_iteration(state_path, state)
    return True, (
        "Ultrawork active — continue parallel work. "
        "Track pending_tasks in ultrawork-state.json or set complete:true when finished."
    )


def main() -> None:
    try:
        hook_input = json.load(sys.stdin)
    except json.JSONDecodeError:
        emit({})
        return

    if hook_input.get("status") != "completed":
        emit({})
        return

    for handler in (ralph_followup, autopilot_followup, ultrawork_followup):
        should_continue, message = handler()
        if should_continue and message:
            emit({"followup_message": message})
            return

    emit({})


if __name__ == "__main__":
    main()
