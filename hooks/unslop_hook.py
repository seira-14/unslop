#!/usr/bin/env python3
"""Cross-platform PostToolUse hook for unslop.

Reads tool-use JSON from stdin (Claude Code / compatible hook protocol),
extracts the edited file path, and runs unslop_audit.py on it.
Never blocks edits catastrophically; prints actionable warnings to stderr
if the edited file exceeds slop thresholds.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

SCRIPTS_DIR = Path(__file__).resolve().parent.parent / "skills" / "unslop" / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import unslop_audit  # noqa: E402


def extract_file_path(payload: dict) -> Path | None:
    tool_input = payload.get("tool_input") or {}
    for key in ("file_path", "path", "target_file"):
        val = tool_input.get(key)
        if isinstance(val, str) and val.strip():
            return Path(val)
    return None


def main() -> int:
    raw = sys.stdin.read().strip()
    if not raw:
        return 0
    try:
        payload = json.loads(raw)
    except json.JSONDecodeError:
        return 0

    target = extract_file_path(payload)
    if target is None or not target.exists() or not target.is_file():
        return 0

    ext = target.suffix.lower()
    if ext not in (unslop_audit.PROSE_EXTS | unslop_audit.UI_EXTS | unslop_audit.CODE_EXTS):
        return 0

    results, passed = unslop_audit.run_audit([str(target)], mode="auto", max_score=35)
    if not passed and results:
        res = results[0]
        print(
            f"[unslop hook] {res['file']} flagged in {res['mode']} mode "
            f"({len(res['findings'])} finding(s)). Run: python skills/unslop/scripts/unslop_audit.py {res['file']}",
            file=sys.stderr,
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
