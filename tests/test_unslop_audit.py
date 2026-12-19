"""Unit tests for unslop_audit.py and unslop_hook.py."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = ROOT_DIR / "skills" / "unslop" / "scripts"
HOOKS_DIR = ROOT_DIR / "hooks"
sys.path.insert(0, str(SCRIPTS_DIR))

import unslop_audit  # noqa: E402


SLOP_PROSE = """
Great question! Let's dive in. In today's fast-paced digital landscape, our platform
serves as a testament to seamless innovation — and it's not just faster, it's a
pivotal turning point. Studies show that robust workflows foster intricate interplay.
I hope this helps! Let that sink in!
"""

CLEAN_PROSE = """
Exporting a 2 GB dataset now takes 11 minutes, down from 14.

We rewrote the CSV serializer to stream rows directly to disk instead of buffering
every row in memory. Peak RAM usage dropped from 3.4 GB to 180 MB on our benchmark
machine. Run `export --stream` if you process tables larger than 500 MB.
"""

SLOP_UI = """
<div class="bg-gradient-to-r from-purple-600 to-blue-500 rounded-xl">
  <h1>🚀 Welcome</h1>
  <p>Lorem ipsum dolor sit amet</p>
  <span>Oops! Something went wrong!</span>
</div>
"""

CLEAN_UI = """
<main class="mx-auto max-w-2xl px-6 py-12 bg-stone-50 text-stone-900">
  <h1 class="text-3xl font-semibold tracking-tight">Roti Pagi Sourdough</h1>
  <p class="mt-3 text-base text-stone-700">Baked at 05:30 daily in Cihapit, Bandung.</p>
  <button type="button" class="mt-6 rounded-md bg-amber-900 px-4 py-2 text-white">
    Order morning loaf
  </button>
</main>
"""

SLOP_CODE = """
def sync_users():
    # Here we fetch all users from the API
    try:
        raise NotImplementedError("TODO: implement")
    except Exception:
        pass
"""

CLEAN_CODE = """
def parse_port(raw: str) -> int:
    port = int(raw.strip())
    if not 1 <= port <= 65535:
        raise ValueError(f"Port out of range: {port}")
    return port
"""

SLOP_PROSE_ID = """
Tentu! Berikut adalah pembahasan lengkapnya. Di era digital yang serba cepat ini, kecepatan adalah segalanya.
Platform kami bukan sekadar alat, melainkan solusi menyeluruh untuk transformasi digital Anda.
Tidak dapat dipungkiri bahwa tim kami telah berhasil menggali lebih dalam dan merajut inovasi yang memainkan peran penting di industri.
Mari kita selami fitur-fitur revolusioner yang wajib dimiliki ini. Semoga membantu!
"""

CLEAN_PROSE_ID = """
Ekspor 2 GB data sekarang selesai dalam 11 menit, turun dari 14 menit.
Tim menulis ulang serializer CSV supaya setiap baris langsung dialirkan ke disk, bukan ditampung dulu di memori seperti versi sebelumnya.
RAM puncak turun ke 180 MB.
Jalankan `ekspor --stream` untuk tabel di atas 500 MB.
"""


class UnslopAuditTests(unittest.TestCase):
    def test_prose_slop_scores_high(self) -> None:
        res = unslop_audit.audit_prose(Path("post.md"), SLOP_PROSE, "blog")
        self.assertGreater(res["score"], 40)
        names = {f["pattern"] for f in res["findings"]}
        self.assertIn("chatbot_artifacts", names)
        self.assertIn("ai_vocabulary", names)
        self.assertIn("significance_inflation", names)

    def test_clean_prose_scores_low(self) -> None:
        res = unslop_audit.audit_prose(Path("README.md"), CLEAN_PROSE, "docs")
        self.assertLessEqual(res["score"], 20)
        self.assertEqual(res["verdict"], "clean")

    def test_indonesian_slop_scores_high(self) -> None:
        res = unslop_audit.audit_prose(Path("artikel.md"), SLOP_PROSE_ID, "blog", lang="id")
        self.assertEqual(res["lang"], "id")
        self.assertGreater(res["score"], 40)
        names = {f["pattern"] for f in res["findings"]}
        self.assertIn("id_significance_inflation", names)
        self.assertIn("id_negative_parallelism", names)
        self.assertIn("id_chatbot_artifacts", names)
        self.assertIn("id_borrowed_authority", names)
        self.assertIn("id_ai_vocabulary", names)
        self.assertIn("id_tutorial_scaffolding", names)

    def test_clean_indonesian_scores_low(self) -> None:
        res = unslop_audit.audit_prose(Path("artikel.md"), CLEAN_PROSE_ID, "blog", lang="id")
        self.assertLessEqual(res["score"], 20)
        self.assertEqual(res["verdict"], "clean")

    def test_indonesian_patterns_do_not_run_in_default_english_mode(self) -> None:
        res = unslop_audit.audit_prose(Path("artikel.md"), SLOP_PROSE_ID, "blog")
        names = {f["pattern"] for f in res["findings"]}
        self.assertNotIn("id_significance_inflation", names)
        self.assertNotIn("id_tutorial_scaffolding", names)

    def test_strip_non_prose_ignores_code_frontmatter_and_blockquotes(self) -> None:
        doc = (
            "---\nname: test\ndescription: seamless delve tapestry\n---\n\n"
            "> Great question! Let's delve into this tapestry.\n\n"
            "```python\n# Great question! delve\n```\n\n"
            "We fixed the parser timeout.\n"
        )
        res = unslop_audit.audit_prose(Path("guide.md"), doc, "docs")
        self.assertEqual(res["score"], 0)
        self.assertEqual(res["findings"], [])

    def test_commit_profile_flags_vague_commit_verbs(self) -> None:
        msg = "feat: improves robustness and enhances functionality"
        res = unslop_audit.audit_prose(Path("COMMIT_EDITMSG"), msg, "commit")
        names = {f["pattern"] for f in res["findings"]}
        self.assertIn("ai_commit_verbs", names)
        self.assertGreater(res["score"], 25)

    def test_ui_slop_flags_errors_and_warnings(self) -> None:
        res = unslop_audit.audit_ui(Path("Hero.tsx"), SLOP_UI)
        rules = {f["rule"] for f in res["findings"]}
        self.assertIn("purple-gradient-slop", rules)
        self.assertIn("lorem-ipsum", rules)
        self.assertIn("emoji-ui-icon", rules)
        self.assertIn("apologetic-error-copy", rules)
        self.assertGreaterEqual(res["errors"], 2)

    def test_clean_ui_has_zero_findings(self) -> None:
        res = unslop_audit.audit_ui(Path("Home.html"), CLEAN_UI)
        self.assertEqual(res["errors"], 0)
        self.assertEqual(res["warnings"], 0)

    def test_css_missing_reduced_motion_flagged(self) -> None:
        css = "@keyframes fadeIn { from { opacity: 0; } to { opacity: 1; } }"
        res = unslop_audit.audit_ui(Path("app.css"), css)
        rules = {f["rule"] for f in res["findings"]}
        self.assertIn("missing-reduced-motion", rules)
        self.assertEqual(res["errors"], 1)

    def test_code_slop_flags_silent_except_and_stubs(self) -> None:
        res = unslop_audit.audit_code(Path("sync.py"), SLOP_CODE)
        rules = {f["rule"] for f in res["findings"]}
        self.assertIn("silent-exception-swallow", rules)
        self.assertIn("unfinished-stub", rules)
        self.assertIn("ai-narration-comment", rules)
        self.assertEqual(res["errors"], 2)

    def test_clean_code_has_zero_findings(self) -> None:
        res = unslop_audit.audit_code(Path("ports.py"), CLEAN_CODE)
        self.assertEqual(res["errors"], 0)
        self.assertEqual(res["warnings"], 0)

    def test_code_audit_flags_typescript_suppression_shortcuts(self) -> None:
        ts_source = "// @ts-ignore\nexport const raw = payload as any;\n"
        res = unslop_audit.audit_code(Path("client.ts"), ts_source)
        rules = {f["rule"] for f in res["findings"]}
        self.assertIn("type-suppression-shortcut", rules)
        self.assertEqual(res["errors"], 0)
        self.assertEqual(res["warnings"], 2)

    def test_code_audit_flags_chained_type_assertions(self) -> None:
        ts_source = "export const user = raw as unknown as User;\nexport const modes = ['a', 'b'] as const;\n"
        res = unslop_audit.audit_code(Path("parse.ts"), ts_source)
        rules = {f["rule"] for f in res["findings"]}
        self.assertIn("chained-type-assertion", rules)
        self.assertEqual(res["errors"], 0)
        self.assertEqual(res["warnings"], 1)

    def test_iter_target_files_skips_nested_build_dirs_not_parent_path(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            docs = Path(tmp) / "build" / "docs"
            docs.mkdir(parents=True)
            guide = docs / "guide.md"
            guide.write_text(CLEAN_PROSE, encoding="utf-8")
            nested = docs / "node_modules"
            nested.mkdir()
            (nested / "ignored.md").write_text(SLOP_PROSE, encoding="utf-8")

            found = unslop_audit.iter_target_files([str(docs)], "auto")
            self.assertEqual(found, [guide])

    def test_cli_strict_exit_codes_json_and_github(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            slop_file = Path(tmp) / "slop.md"
            slop_file.write_text(SLOP_PROSE, encoding="utf-8")

            proc_json = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "unslop_audit.py"), "--strict", "--json", str(slop_file)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc_json.returncode, 2)
            payload = json.loads(proc_json.stdout)
            self.assertFalse(payload["passed"])

            proc_gh = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "unslop_audit.py"), "--strict", "--github", str(slop_file)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc_gh.returncode, 2)
            self.assertIn("::error file=", proc_gh.stdout)

    def test_cli_lang_id_sets_lang_and_fails_strict(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            slop_file = Path(tmp) / "artikel.md"
            slop_file.write_text(SLOP_PROSE_ID, encoding="utf-8")

            proc = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "unslop_audit.py"), "--lang=id", "--strict", "--json", str(slop_file)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 2)
            payload = json.loads(proc.stdout)
            self.assertEqual(payload["results"][0]["lang"], "id")
            self.assertGreater(payload["results"][0]["score"], 40)

    def test_post_write_hook_warns_on_slop_without_failing(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            slop_file = Path(tmp) / "draft.md"
            slop_file.write_text(SLOP_PROSE, encoding="utf-8")
            hook_input = json.dumps({"tool_input": {"file_path": str(slop_file)}})
            proc = subprocess.run(
                [sys.executable, str(HOOKS_DIR / "unslop_hook.py")],
                input=hook_input,
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0)
            self.assertIn("[unslop hook]", proc.stderr)


if __name__ == "__main__":
    unittest.main()
