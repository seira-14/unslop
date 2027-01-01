"""Unit tests for skills/unslop/scripts/unslop_mcp.py."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT_DIR / "skills" / "unslop" / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import unslop_mcp  # noqa: E402


class UnslopMcpTests(unittest.TestCase):
    def test_initialize_and_tools_list_schema(self) -> None:
        init_resp = unslop_mcp.handle_message({"jsonrpc": "2.0", "id": 1, "method": "initialize"})
        self.assertIsNotNone(init_resp)
        assert init_resp is not None
        self.assertEqual(init_resp["result"]["serverInfo"]["name"], "unslop-audit")

        list_resp = unslop_mcp.handle_message({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        assert list_resp is not None
        tools = list_resp["result"]["tools"]
        self.assertEqual(len(tools), 1)
        tool = tools[0]
        self.assertEqual(tool["name"], "audit")
        props = tool["inputSchema"]["properties"]
        for key in ("target", "mode", "profile", "lang", "max_score", "against"):
            self.assertIn(key, props)
        self.assertEqual(tool["inputSchema"]["required"], ["target"])

    def test_tools_call_audits_file_over_stdio(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            sample = Path(tmp) / "post.md"
            sample.write_text(
                "Great question! Let's delve into this seamless tapestry.\n",
                encoding="utf-8",
            )
            requests = "\n".join(
                [
                    json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize"}),
                    json.dumps({"jsonrpc": "2.0", "method": "notifications/initialized"}),
                    json.dumps(
                        {
                            "jsonrpc": "2.0",
                            "id": 2,
                            "method": "tools/call",
                            "params": {
                                "name": "audit",
                                "arguments": {"target": str(sample), "mode": "prose", "profile": "blog"},
                            },
                        }
                    ),
                ]
            ) + "\n"

            proc = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "unslop_mcp.py")],
                input=requests,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0)
            lines = [json.loads(line) for line in proc.stdout.strip().splitlines() if line.strip()]
            self.assertEqual(len(lines), 2)
            call_res = lines[1]["result"]
            self.assertFalse(call_res["isError"])
            report = json.loads(call_res["content"][0]["text"])
            self.assertFalse(report["passed"])
            self.assertGreater(report["results"][0]["score"], 25)

    def test_tools_call_missing_file_returns_error_result(self) -> None:
        resp = unslop_mcp.handle_message(
            {
                "jsonrpc": "2.0",
                "id": 3,
                "method": "tools/call",
                "params": {"name": "audit", "arguments": {"target": "does-not-exist.md"}},
            }
        )
        assert resp is not None
        self.assertTrue(resp["result"]["isError"])


if __name__ == "__main__":
    unittest.main()
