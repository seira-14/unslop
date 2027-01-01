#!/usr/bin/env python3
"""Zero-dependency stdio MCP server exposing unslop_audit as an `audit` tool.

Reads newline-delimited JSON-RPC 2.0 requests from stdin and writes JSON-RPC
responses to stdout so any MCP host (Claude Desktop, Claude Code, Cursor,
Antigravity) can call `unslop_audit.py` without extra dependencies.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, TextIO

SCRIPTS_DIR = Path(__file__).resolve().parent
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import unslop_audit  # noqa: E402

PROTOCOL_VERSION = "2024-11-05"
SERVER_INFO = {"name": "unslop-audit", "version": "1.1.0"}

AUDIT_TOOL: dict[str, Any] = {
    "name": "audit",
    "description": (
        "Audit a file or folder for AI slop across prose, UI, or code. "
        "Returns a JSON report with pass/fail status, scores, and line findings."
    ),
    "inputSchema": {
        "type": "object",
        "properties": {
            "target": {
                "type": "string",
                "description": "File or folder path to audit.",
            },
            "mode": {
                "type": "string",
                "enum": ["auto", "prose", "ui", "code"],
                "default": "auto",
                "description": "Audit mode. Defaults to auto-detection by file extension.",
            },
            "profile": {
                "type": "string",
                "enum": ["blog", "docs", "academic", "commit"],
                "description": "Optional prose profile override.",
            },
            "lang": {
                "type": "string",
                "enum": ["en", "id", "es", "zh"],
                "default": "en",
                "description": "Prose language pattern set (en, id, es, zh).",
            },
            "max_score": {
                "type": "integer",
                "default": 25,
                "minimum": 0,
                "maximum": 100,
                "description": "Maximum allowed prose slop score before failing.",
            },
            "against": {
                "type": "string",
                "description": "Optional original prose file path to compare one revised prose file against.",
            },
        },
        "required": ["target"],
    },
}


def run_audit_tool(arguments: dict[str, Any]) -> dict[str, Any]:
    """Validate tool arguments, run unslop_audit, and return an MCP tool result."""
    target = arguments.get("target")
    if not isinstance(target, str) or not target.strip():
        return {
            "isError": True,
            "content": [{"type": "text", "text": "Missing required string argument: target"}],
        }

    mode = str(arguments.get("mode") or "auto")
    if mode not in {"auto", "prose", "ui", "code"}:
        return {
            "isError": True,
            "content": [{"type": "text", "text": f"Invalid mode: {mode}"}],
        }

    profile = arguments.get("profile")
    if profile is not None and profile not in {"blog", "docs", "academic", "commit"}:
        return {
            "isError": True,
            "content": [{"type": "text", "text": f"Invalid profile: {profile}"}],
        }

    lang = str(arguments.get("lang") or "en")
    if lang not in {"en", "id", "es", "zh"}:
        return {
            "isError": True,
            "content": [{"type": "text", "text": f"Invalid lang: {lang}"}],
        }

    raw_max_score = arguments.get("max_score", 25)
    if not isinstance(raw_max_score, int) or isinstance(raw_max_score, bool):
        return {
            "isError": True,
            "content": [{"type": "text", "text": "max_score must be an integer"}],
        }

    against_raw = arguments.get("against")
    against_path: Path | None = None
    if against_raw is not None:
        if not isinstance(against_raw, str) or not against_raw.strip():
            return {
                "isError": True,
                "content": [{"type": "text", "text": "against must be a non-empty file path"}],
            }
        against_path = Path(against_raw)
        target_path = Path(target)
        if mode not in {"auto", "prose"} or not target_path.is_file() or not against_path.is_file():
            return {
                "isError": True,
                "content": [
                    {
                        "type": "text",
                        "text": "against requires existing prose files for both target and against",
                    }
                ],
            }

    try:
        results, passed = unslop_audit.run_audit(
            [target],
            mode=mode,
            profile=profile,
            max_score=raw_max_score,
            lang=lang,
            against=against_path,
        )
    except FileNotFoundError as exc:
        return {"isError": True, "content": [{"type": "text", "text": str(exc)}]}

    report = {"passed": passed, "results": results}
    return {
        "isError": False,
        "content": [{"type": "text", "text": json.dumps(report, indent=2)}],
    }


def handle_message(msg: dict[str, Any]) -> dict[str, Any] | None:
    """Process one JSON-RPC 2.0 request and return a response dict (or None for notifications)."""
    method = msg.get("method")
    msg_id = msg.get("id")
    params = msg.get("params") or {}

    if msg_id is None:
        return None

    if method == "initialize":
        return {
            "jsonrpc": "2.0",
            "id": msg_id,
            "result": {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {}},
                "serverInfo": SERVER_INFO,
            },
        }

    if method == "ping":
        return {"jsonrpc": "2.0", "id": msg_id, "result": {}}

    if method == "tools/list":
        return {"jsonrpc": "2.0", "id": msg_id, "result": {"tools": [AUDIT_TOOL]}}

    if method == "tools/call":
        name = params.get("name")
        if name != "audit":
            return {
                "jsonrpc": "2.0",
                "id": msg_id,
                "error": {"code": -32602, "message": f"Unknown tool: {name}"},
            }
        arguments = params.get("arguments") or {}
        if not isinstance(arguments, dict):
            return {
                "jsonrpc": "2.0",
                "id": msg_id,
                "error": {"code": -32602, "message": "Tool arguments must be an object"},
            }
        return {"jsonrpc": "2.0", "id": msg_id, "result": run_audit_tool(arguments)}

    return {
        "jsonrpc": "2.0",
        "id": msg_id,
        "error": {"code": -32601, "message": f"Method not found: {method}"},
    }


def serve_stdio(stdin: TextIO = sys.stdin, stdout: TextIO = sys.stdout) -> int:
    """Run the stdio JSON-RPC loop until EOF."""
    for raw_line in stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            err = {"jsonrpc": "2.0", "id": None, "error": {"code": -32700, "message": "Parse error"}}
            stdout.write(json.dumps(err) + "\n")
            stdout.flush()
            continue

        response = handle_message(msg)
        if response is not None:
            stdout.write(json.dumps(response) + "\n")
            stdout.flush()
    return 0


def main() -> int:
    return serve_stdio()


if __name__ == "__main__":
    raise SystemExit(main())
