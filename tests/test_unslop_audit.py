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

SLOP_PROSE_ES = """
¡Claro! Aquí tienes la guía definitiva. En la era digital, la innovación marca un antes y un después.
Nuestra solución integral es más que una simple herramienta: no es solo software, sino una experiencia revolucionaria.
No hay duda de que cabe destacar que los estudios demuestran que los expertos aseguran que este enfoque juega un papel crucial.
Vamos a sumergirnos en este panorama digital. Sin más preámbulos, vamos a explorar el futuro con un análisis exhaustivo.
En el fondo, todo se reduce a esto: es hora de dar el salto. ¡Únete a la revolución! Espero que esto ayude.
"""

CLEAN_PROSE_ES = """
Exportar un conjunto de datos de 2 GB ahora tarda 11 minutos, antes tardaba 14.
Cambiamos el serializador de CSV para escribir cada fila directamente en disco en lugar de guardarla en memoria.
El uso máximo de RAM bajó de 3,4 GB a 180 MB en la máquina de pruebas.
Ejecuta `export --stream` si procesas tablas de más de 500 MB.
"""

SLOP_PROSE_ZH = """
当然可以！这是一个很好的问题。在当今快速发展的数字时代，人工智能正在深刻改变我们的生活。
这款工具不仅是一个解决方案，更是引领未来的全新范式，为开发者赋能，助力企业开启新篇章。
值得注意的是，研究表明，深入探讨这一话题至关重要。众所周知，它扮演着关键的角色。
让我们一起来探索其中的奥秘。归根结底，真正重要的是行动。未来已来，让我们一起拥抱新时代！希望这些内容对你有所帮助。
"""

CLEAN_PROSE_ZH = """
导出 2 GB 数据集现在需要 11 分钟，之前需要 14 分钟。
我们重写了 CSV 序列化器，让每一行直接写入磁盘，不再先把整张表缓存在内存里。
基准测试机器上的峰值内存从 3.4 GB 降到 180 MB。
如果处理超过 500 MB 的表格，请运行 `export --stream`。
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

    def test_spanish_slop_scores_high(self) -> None:
        res = unslop_audit.audit_prose(Path("articulo.md"), SLOP_PROSE_ES, "blog", lang="es")
        self.assertEqual(res["lang"], "es")
        self.assertGreater(res["score"], 40)
        names = {f["pattern"] for f in res["findings"]}
        self.assertIn("es_significance_inflation", names)
        self.assertIn("es_negative_parallelism", names)
        self.assertIn("es_chatbot_artifacts", names)
        self.assertIn("es_borrowed_authority", names)
        self.assertIn("es_ai_vocabulary", names)
        self.assertIn("es_tutorial_scaffolding", names)
        self.assertIn("es_citation_laundering", names)

    def test_clean_spanish_scores_low(self) -> None:
        res = unslop_audit.audit_prose(Path("articulo.md"), CLEAN_PROSE_ES, "blog", lang="es")
        self.assertLessEqual(res["score"], 20)
        self.assertEqual(res["verdict"], "clean")

    def test_chinese_slop_scores_high(self) -> None:
        res = unslop_audit.audit_prose(Path("wenzhang.md"), SLOP_PROSE_ZH, "blog", lang="zh")
        self.assertEqual(res["lang"], "zh")
        self.assertGreater(res["score"], 40)
        names = {f["pattern"] for f in res["findings"]}
        self.assertIn("zh_significance_inflation", names)
        self.assertIn("zh_negative_parallelism", names)
        self.assertIn("zh_chatbot_artifacts", names)
        self.assertIn("zh_borrowed_authority", names)
        self.assertIn("zh_ai_vocabulary", names)
        self.assertIn("zh_tutorial_scaffolding", names)
        self.assertIn("zh_citation_laundering", names)

    def test_clean_chinese_scores_low(self) -> None:
        res = unslop_audit.audit_prose(Path("wenzhang.md"), CLEAN_PROSE_ZH, "blog", lang="zh")
        self.assertLessEqual(res["score"], 20)
        self.assertEqual(res["verdict"], "clean")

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

    def test_tailwind_v4_theme_purple_gradient_flagged(self) -> None:
        css = (
            "@import \"tailwindcss\";\n"
            "@theme {\n"
            "  --background-image-hero: linear-gradient(135deg, var(--color-violet-500), var(--color-sky-400));\n"
            "}\n"
        )
        res = unslop_audit.audit_ui(Path("theme.css"), css)
        rules = {f["rule"] for f in res["findings"]}
        self.assertIn("tailwind-theme-purple-gradient", rules)
        self.assertEqual(res["errors"], 1)

    def test_tailwind_v4_theme_named_gradient_clean(self) -> None:
        css = (
            "@import \"tailwindcss\";\n"
            "@theme {\n"
            "  --background-image-hero: linear-gradient(135deg, var(--color-stone-100), var(--color-amber-200));\n"
            "}\n"
        )
        res = unslop_audit.audit_ui(Path("theme.css"), css)
        self.assertEqual(res["errors"], 0)
        self.assertEqual(res["warnings"], 0)

    def test_decorative_pulse_dot_flagged_but_status_indicator_clean(self) -> None:
        decorative = '<span class="inline-block size-2 rounded-full bg-emerald-500 animate-pulse"></span><span>Online</span>'
        res = unslop_audit.audit_ui(Path("Status.jsx"), decorative)
        rules = {f["rule"] for f in res["findings"]}
        self.assertIn("decorative-pulse-dot", rules)
        self.assertGreaterEqual(res["warnings"], 1)

        status = '<span role="status" aria-live="polite" class="size-2 rounded-full bg-emerald-500 animate-pulse"></span>'
        res_status = unslop_audit.audit_ui(Path("LiveStatus.jsx"), status)
        self.assertNotIn("decorative-pulse-dot", {f["rule"] for f in res_status["findings"]})

    def test_font_sans_with_unloaded_inter_flagged(self) -> None:
        html = (
            '<div class="font-sans">Roti Pagi</div>\n'
            "<style>body { font-family: Inter, sans-serif; }</style>\n"
        )
        res = unslop_audit.audit_ui(Path("page.html"), html)
        rules = {f["rule"] for f in res["findings"]}
        self.assertIn("font-sans-inter-unloaded", rules)

        loaded = (
            '<div class="font-sans">Roti Pagi</div>\n'
            "<style>body { font-family: Inter, sans-serif; }</style>\n"
            "<script>import { Inter } from 'next/font/google';</script>\n"
        )
        res_loaded = unslop_audit.audit_ui(Path("page.tsx"), loaded)
        self.assertNotIn("font-sans-inter-unloaded", {f["rule"] for f in res_loaded["findings"]})

    def test_clickable_div_without_role_or_tabindex_flagged(self) -> None:
        clickable = '<div onClick={() => setOpen(true)} className="cursor-pointer">Open</div>'
        res = unslop_audit.audit_ui(Path("Menu.jsx"), clickable)
        self.assertIn("clickable-div", {f["rule"] for f in res["findings"]})
        self.assertGreaterEqual(res["warnings"], 1)

        accessible = (
            '<div onClick={() => setOpen(true)} role="button" tabIndex={0}>Open</div>'
            '<button type="button" onClick={() => setOpen(true)}>Open</button>'
        )
        res_accessible = unslop_audit.audit_ui(Path("Menu.jsx"), accessible)
        self.assertNotIn("clickable-div", {f["rule"] for f in res_accessible["findings"]})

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

    def test_cli_lang_es_and_zh_set_lang_and_fail_strict(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            for lang, name, sample in (
                ("es", "articulo.md", SLOP_PROSE_ES),
                ("zh", "wenzhang.md", SLOP_PROSE_ZH),
            ):
                slop_file = Path(tmp) / name
                slop_file.write_text(sample, encoding="utf-8")
                proc = subprocess.run(
                    [
                        sys.executable,
                        str(SCRIPTS_DIR / "unslop_audit.py"),
                        f"--lang={lang}",
                        "--strict",
                        "--json",
                        str(slop_file),
                    ],
                    capture_output=True,
                    text=True,
                    check=False,
                )
                self.assertEqual(proc.returncode, 2, msg=f"{lang}: {proc.stderr}")
                payload = json.loads(proc.stdout)
                self.assertEqual(payload["results"][0]["lang"], lang)
                self.assertGreater(payload["results"][0]["score"], 40)

    def test_cli_sarif_export_for_ui_findings_and_strict_exit(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            slop_file = Path(tmp) / "Hero.tsx"
            slop_file.write_text(SLOP_UI, encoding="utf-8")

            proc = subprocess.run(
                [
                    sys.executable,
                    str(SCRIPTS_DIR / "unslop_audit.py"),
                    "--mode=ui",
                    "--strict",
                    "--sarif",
                    str(slop_file),
                ],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 2)
            payload = json.loads(proc.stdout)
            self.assertEqual(payload["version"], "2.1.0")
            self.assertIn("sarif-2.1.0.json", payload["$schema"])
            run = payload["runs"][0]
            self.assertEqual(run["tool"]["driver"]["name"], "unslop_audit")
            self.assertFalse(run["properties"]["passed"])
            self.assertGreater(len(run["tool"]["driver"]["rules"]), 0)
            self.assertGreater(len(run["results"]), 0)
            rules_by_id = {rule["id"]: rule for rule in run["tool"]["driver"]["rules"]}
            result = run["results"][0]
            self.assertIn(result["ruleId"], rules_by_id)
            self.assertIn(result["level"], {"error", "warning", "note"})
            self.assertTrue(result["message"]["text"])
            location = result["locations"][0]["physicalLocation"]
            self.assertTrue(location["artifactLocation"]["uri"].endswith("Hero.tsx"))
            self.assertGreaterEqual(location["region"]["startLine"], 1)
            purple = [r for r in run["results"] if r["ruleId"].endswith("purple-gradient-slop")]
            self.assertEqual(len(purple), 1)
            self.assertEqual(purple[0]["level"], "error")

    def test_cli_sarif_export_for_prose_threshold_and_clean_pass(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            slop_file = Path(tmp) / "slop.md"
            slop_file.write_text(SLOP_PROSE, encoding="utf-8")
            clean_file = Path(tmp) / "clean.md"
            clean_file.write_text(CLEAN_UI, encoding="utf-8")

            proc = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "unslop_audit.py"), "--strict", "--sarif", str(slop_file)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 2)
            payload = json.loads(proc.stdout)
            run = payload["runs"][0]
            threshold = [r for r in run["results"] if r["ruleId"] == "unslop/prose/score-threshold"]
            self.assertEqual(len(threshold), 1)
            self.assertEqual(threshold[0]["level"], "error")
            self.assertIn("exceeds threshold", threshold[0]["message"]["text"])

            proc_clean = subprocess.run(
                [sys.executable, str(SCRIPTS_DIR / "unslop_audit.py"), "--strict", "--sarif", str(clean_file)],
                capture_output=True,
                text=True,
                check=False,
            )
            self.assertEqual(proc_clean.returncode, 0)
            clean_payload = json.loads(proc_clean.stdout)
            clean_run = clean_payload["runs"][0]
            self.assertTrue(clean_run["properties"]["passed"])
            self.assertEqual(clean_run["results"], [])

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
