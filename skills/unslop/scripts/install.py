#!/usr/bin/env python3
"""install.py — cross-platform installer for the unslop skill.

Copies skills/unslop into global or project-local skill directories for
Claude Code, Google Antigravity, Codex CLI, Gemini CLI, OpenCode, or Cursor.
"""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path

SKILL_SRC = Path(__file__).resolve().parent.parent
REPO_ROOT = SKILL_SRC.parent.parent


def install_skill_dir(dest_dir: Path, dry_run: bool) -> None:
    if dry_run:
        print(f"[dry-run] copy {SKILL_SRC} -> {dest_dir}")
        return
    if dest_dir.exists():
        shutil.rmtree(dest_dir)
    dest_dir.parent.mkdir(parents=True, exist_ok=True)
    shutil.copytree(SKILL_SRC, dest_dir)
    print(f"Installed unslop skill -> {dest_dir}")


def install_cursor_rule(dest_file: Path, dry_run: bool) -> None:
    src = REPO_ROOT / ".cursor" / "rules" / "unslop.mdc"
    if not src.exists():
        raise FileNotFoundError(f"Missing Cursor rule source: {src}")
    if dry_run:
        print(f"[dry-run] copy {src} -> {dest_file}")
        return
    dest_file.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(src, dest_file)
    print(f"Installed Cursor rule -> {dest_file}")


def resolve_targets(target: str, project_dir: Path) -> list[tuple[str, Path]]:
    home = Path.home()
    mapping: dict[str, tuple[str, Path]] = {
        "claude": ("skill", home / ".claude" / "skills" / "unslop"),
        "antigravity": ("skill", home / ".gemini" / "config" / "skills" / "unslop"),
        "gemini": ("skill", home / ".gemini" / "skills" / "unslop"),
        "codex": ("skill", home / ".codex" / "skills" / "unslop"),
        "opencode": ("skill", home / ".config" / "opencode" / "skills" / "unslop"),
        "project": ("skill", project_dir / ".agents" / "skills" / "unslop"),
        "cursor": ("cursor", project_dir / ".cursor" / "rules" / "unslop.mdc"),
    }
    if target == "all":
        return list(mapping.values())
    if target == "auto":
        detected: list[tuple[str, Path]] = []
        if (home / ".claude").exists():
            detected.append(mapping["claude"])
        if (home / ".gemini").exists():
            detected.append(mapping["antigravity"])
        if (home / ".codex").exists():
            detected.append(mapping["codex"])
        return detected or [mapping["project"]]
    return [mapping[target]]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Install the unslop skill into AI harnesses.")
    parser.add_argument(
        "--target",
        choices=["auto", "claude", "antigravity", "gemini", "codex", "opencode", "cursor", "project", "all"],
        default="auto",
        help="Target AI coding harness (default: auto-detect existing global configs)",
    )
    parser.add_argument(
        "--project-dir",
        type=Path,
        default=Path.cwd(),
        help="Project directory for project/cursor installs (default: cwd)",
    )
    parser.add_argument("--dry-run", action="store_true", help="Print planned actions without writing files")
    args = parser.parse_args(argv)

    for kind, dest in resolve_targets(args.target, args.project_dir.resolve()):
        if kind == "cursor":
            install_cursor_rule(dest, args.dry_run)
        else:
            install_skill_dir(dest, args.dry_run)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
