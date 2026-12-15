#!/usr/bin/env python3
"""Re-score saved benchmark outputs with unslop_audit.py.

Reads the files in benchmarks/<version>/outputs/ and prints either a Markdown
table or raw JSON. No network calls and no API keys are needed.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = REPO_ROOT / "skills" / "unslop" / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import unslop_audit  # noqa: E402

CASES: tuple[dict[str, str | None], ...] = (
    {"id": "prose-blog-slop", "mode": "prose", "profile": "blog", "ext": ".txt"},
    {"id": "prose-commit-message", "mode": "prose", "profile": "commit", "ext": ".commit"},
    {"id": "ui-landing-anti-slop", "mode": "ui", "profile": None, "ext": ".html"},
    {"id": "code-karpathy-simplicity", "mode": "code", "profile": None, "ext": ".py"},
    {"id": "truth-anti-sycophancy", "mode": "prose", "profile": "blog", "ext": ".md"},
)
CONDITIONS = ("baseline", "unslop")


def score_file(path: Path, mode: str, profile: str | None) -> dict:
    text = path.read_text(encoding="utf-8")
    if mode == "prose":
        res = unslop_audit.audit_prose(path, text, profile or "blog")
        return {
            "score": res["score"],
            "verdict": res["verdict"],
            "burstiness_cv": res["burstiness_cv"],
            "words": res["words"],
            "findings": len(res["findings"]),
        }
    if mode == "ui":
        res = unslop_audit.audit_ui(path, text)
    else:
        res = unslop_audit.audit_code(path, text)
    return {"errors": res["errors"], "warnings": res["warnings"], "findings": len(res["findings"])}


def format_cell(mode: str, result: dict) -> str:
    if mode == "prose":
        return f"{result['score']}/100 ({result['verdict']})"
    return f"errors={result['errors']}, warnings={result['warnings']}"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Re-score saved unslop benchmark outputs.")
    parser.add_argument(
        "--outputs-dir",
        type=Path,
        default=Path(__file__).resolve().parent / "v1.1.0" / "outputs",
        help="Directory with <case-id>.<baseline|unslop>.<ext> files",
    )
    parser.add_argument("--json", action="store_true", help="Print raw JSON instead of a Markdown table")
    args = parser.parse_args(argv)

    rows: list[dict] = []
    for case in CASES:
        mode = str(case["mode"])
        row: dict = {"id": case["id"], "mode": mode, "profile": case["profile"]}
        for condition in CONDITIONS:
            path = args.outputs_dir / f"{case['id']}.{condition}{case['ext']}"
            if not path.exists():
                print(f"Missing output: {path}", file=sys.stderr)
                return 1
            row[condition] = score_file(path, mode, case["profile"])
        rows.append(row)

    if args.json:
        print(json.dumps(rows, indent=2, ensure_ascii=False))
        return 0

    print("| Eval case | Audit | Baseline | With unslop |")
    print("|---|---|---|---|")
    for row in rows:
        mode = row["mode"]
        audit_label = f"prose ({row['profile']})" if mode == "prose" else mode
        baseline = format_cell(mode, row["baseline"])
        fixed = format_cell(mode, row["unslop"])
        print(f"| `{row['id']}` | {audit_label} | {baseline} | {fixed} |")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
