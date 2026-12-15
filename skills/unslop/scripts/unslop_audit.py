#!/usr/bin/env python3
"""unslop_audit — zero-dependency deterministic auditor for prose, UI, and code slop.

Supports three audit modes:
  - prose (.md, .txt, .tex, .rst, COMMIT_EDITMSG): checks 38 AI-writing patterns,
    domain profile carve-outs (blog, docs, academic, commit), and sentence burstiness.
  - ui (.html, .css, .scss, .jsx, .tsx, .vue, .svelte): checks frontend UI slop
    (purple-blue gradients, Lorem Ipsum, decorative emoji icons, generic card shadows,
    unconstrained animations missing prefers-reduced-motion, apologetic error copy).
  - code (.py, .js, .ts, .mjs, .cjs, .go, .rs): checks LLM coding slop (silent
    exception swallowing, unimplemented stubs, AI narration comments, debug leftovers).

Usage:
  python unslop_audit.py README.md
  python unslop_audit.py --profile=docs --strict README.md docs/
  python unslop_audit.py --mode=ui --strict src/
  python unslop_audit.py --mode=code --github src/
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable

PROSE_EXTS = {".md", ".markdown", ".txt", ".tex", ".rst", ".commit"}
UI_EXTS = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte"}
CODE_EXTS = {".py", ".js", ".ts", ".mjs", ".cjs", ".go", ".rs"}
SKIP_DIRS = {".git", "node_modules", "dist", "build", "__pycache__", ".venv", "venv", ".next"}


@dataclass(frozen=True)
class ProsePattern:
    """Single regex-based AI-writing pattern with optional profile multipliers."""

    pid: int
    name: str
    regex: re.Pattern[str]
    weight: float = 1.0
    carveouts: dict[str, float] = field(default_factory=dict)

    def weight_for(self, profile: str) -> float:
        return self.weight * self.carveouts.get(profile, 1.0)


@dataclass(frozen=True)
class StaticRule:
    """Deterministic pattern rule for UI or code slop."""

    rule_id: str
    severity: str  # "warn" | "error"
    message: str
    regex: re.Pattern[str]


def _ic(pattern: str, flags: int = re.IGNORECASE) -> re.Pattern[str]:
    return re.compile(pattern, flags)


PROSE_PATTERNS: tuple[ProsePattern, ...] = (
    ProsePattern(1, "significance_inflation", _ic(r"\b(marking a pivotal moment|indelible mark|(?:evolving|digital|shifting) landscape|(?:key|pivotal) turning point|epochal shift)\b"), 1.6),
    ProsePattern(2, "notability_name_dropping", _ic(r"\b(featured in|covered by|leading expert|active social media presence)\b"), 1.0),
    ProsePattern(3, "superficial_ing_clause", _ic(r",\s*(highlighting|underscoring|emphasizing|symbolizing|reflecting|showcasing|demonstrating)\b"), 1.3),
    ProsePattern(4, "promotional_language", _ic(r"\b(nestled in the heart|breathtaking|stunning|vibrant|boasts?|renowned for|must[- ]visit|groundbreaking|seamless(?:ly)?|thrilled to unveil)\b"), 1.6),
    ProsePattern(5, "vague_attribution", _ic(r"\b(experts? (?:argue|believe|say|note)|industry (?:reports|observers)|some critics note)\b"), 1.5, {"commit": 0.0}),
    ProsePattern(6, "formulaic_challenges", _ic(r"\b(despite (?:its|these) challenges|continues to thrive|future outlook|future prospects)\b"), 1.5),
    ProsePattern(7, "borrowed_authority", _ic(r"\b(at its core|what really matters|the currency of|the architecture of|let that sink in)\b"), 1.6),
    ProsePattern(8, "ai_vocabulary", _ic(r"\b(delve[sd]?|delving|tapestry|testament|intricate|intricacies|interplay|pivotal|foster(?:s|ed|ing)?|garner(?:s|ed|ing)?|underscore[sd]?|elevate[sd]?)\b"), 1.2),
    ProsePattern(9, "copula_avoidance", _ic(r"\b(serves as|stands as|functions as)\s+(?:a|an|the)\b"), 0.9),
    ProsePattern(10, "negative_parallelism", _ic(r"\b(?:it['’]?s|this is)\s+not\s+(?:just|only|merely)\s+[^.!?\n]{1,60}[,;.]\s*(?:it['’]?s|but)\b"), 1.6),
    ProsePattern(11, "rule_of_three", _ic(r"\b[a-z]{3,},\s+[a-z]{3,},\s+and\s+[a-z]{3,}\b"), 0.5),
    ProsePattern(13, "false_ranges", _ic(r"\bfrom\s+(?:the\s+)?\w+\s+to\s+(?:the\s+)?\w+,\s+from\s+(?:the\s+)?\w+\s+to\s+(?:the\s+)?\w+\b"), 1.4),
    ProsePattern(14, "passive_voice", _ic(r"\b(is|are|was|were|been|being)\s+\w+ed\b"), 0.25, {"academic": 0.35}),
    ProsePattern(15, "stacked_hedging", _ic(r"\b(could potentially|might possibly|arguably might|may perhaps)\b"), 1.4),
    ProsePattern(16, "adverb_filler_bloat", _ic(r"\b(in order to|due to the fact that|at this point in time|in today['’]?s\s+\w+|let['’]?s dive in|here['’]?s the thing)\b"), 1.4),
    ProsePattern(17, "em_dash_overuse", re.compile(r"—"), 0.6, {"academic": 0.2}),
    ProsePattern(18, "boldface_decoration", re.compile(r"\*\*[^*\n]{1,35}\*\*"), 0.25, {"docs": 0.1}),
    ProsePattern(19, "inline_header_lists", re.compile(r"^\s*[-*]\s*\*\*[A-Z][^*\n]{1,40}\*\*[: ]", re.MULTILINE), 0.7, {"docs": 0.2}),
    ProsePattern(21, "emoji_bullets", re.compile(r"^\s*(?:[-*]\s*)?[\U0001f300-\U0001faff✅❌💡🚀🔥✨]", re.MULTILINE), 1.4),
    ProsePattern(24, "chatbot_artifacts", _ic(r"\b(great question!?|you['’]?re absolutely right|i hope this helps|happy to help|let me know if you['’]?d like|want me to go deeper)\b"), 2.2),
    ProsePattern(25, "cutoff_disclaimers", _ic(r"\b(as of my (?:last )?(?:training|knowledge)|training cutoff)\b"), 2.0),
    ProsePattern(27, "meta_narration", _ic(r"\b(the rest of this (?:essay|post)|in this section,?\s+we['’]?ll|let me walk you through)\b"), 1.4),
    ProsePattern(29, "hyphenated_spam", _ic(r"\b(cross-functional|data-driven|battle-tested|ai-powered|client-facing|mission-critical|next-generation)\b"), 0.8),
    ProsePattern(30, "citation_laundering", _ic(r"\b(studies show|research (?:shows|suggests|indicates)|the literature reports)\b"), 1.5, {"blog": 0.5, "commit": 0.0}),
    ProsePattern(31, "manuscript_boilerplate", _ic(r"\b(to the best of our knowledge|fills a critical gap|lays the foundation for|of paramount importance)\b"), 1.8, {"blog": 0.4, "docs": 0.3, "commit": 0.0}),
    ProsePattern(32, "tutorial_scaffolding", _ic(r"\b(let['’]?s walk through|before we dive in|without further ado)\b"), 1.5),
    ProsePattern(34, "temporal_hedge_ladder", _ic(r"\b(at the time of writing|as of the present moment)\b"), 1.4),
    ProsePattern(36, "ai_commit_verbs", _ic(r"\b(improves? robustness|enhances? functionality|streamlines? workflow|leverages? \w+ to enhance)\b"), 1.8, {"blog": 0.5, "docs": 0.5, "academic": 0.4}),
    ProsePattern(37, "methodology_pseudo_precision", _ic(r"\b(rigorous analysis|comprehensive study|exhaustive review|meticulous examination|careful evaluation)\b"), 1.2),
)

UI_RULES: tuple[StaticRule, ...] = (
    StaticRule(
        "purple-gradient-slop",
        "error",
        "Avoid default AI purple-to-blue/pink gradient classes unless explicitly specified by the brand.",
        _ic(r"\bfrom-(?:purple|indigo|violet)-\d{2,3}[^\"'\n]*\bto-(?:blue|pink|cyan|fuchsia)-\d{2,3}\b"),
    ),
    StaticRule(
        "lorem-ipsum",
        "error",
        "Replace Lorem Ipsum placeholder text with real domain copy.",
        _ic(r"\blorem\s+ipsum\b"),
    ),
    StaticRule(
        "emoji-ui-icon",
        "warn",
        "Replace decorative Unicode emojis inside UI markup with a consistent SVG icon set.",
        re.compile(r">(?:[^<]{0,20})[🚀✨🔥💡🎉✅](?:[^<]{0,20})<"),
    ),
    StaticRule(
        "apologetic-error-copy",
        "warn",
        "Replace vague apologetic error copy ('Oops!') with specific cause and recovery action.",
        _ic(r"\b(oops!?\s+something went wrong|something went wrong!?)\b"),
    ),
    StaticRule(
        "generic-card-shadow",
        "warn",
        "Avoid repetitive default rgba(0,0,0,0.1) card shadows paired with generic card styling.",
        re.compile(r"rgba\(\s*0\s*,\s*0\s*,\s*0\s*,\s*0?\.1\s*\)"),
    ),
    StaticRule(
        "default-inter-font",
        "warn",
        "Defaulting to Inter/Roboto without deliberate hierarchy often reads as templated UI.",
        _ic(r"font-family\s*:\s*['\"]?(?:Inter|Roboto)\b"),
    ),
    StaticRule(
        "decorative-pulse-bounce",
        "warn",
        "Avoid decorative animate-bounce / animate-pulse loops on static UI elements.",
        re.compile(r"\banimate-(?:bounce|pulse)\b"),
    ),
)

CODE_RULES: tuple[StaticRule, ...] = (
    StaticRule(
        "silent-exception-swallow",
        "error",
        "Never swallow exceptions silently; handle the specific error or propagate it.",
        re.compile(r"except(?:\s+Exception)?\s*:\s*\n\s*pass\b|catch\s*\([^)]*\)\s*\{\s*\}"),
    ),
    StaticRule(
        "unfinished-stub",
        "error",
        "Replace placeholder NotImplementedError or TODO-only stubs with working implementation.",
        re.compile(r"\braise\s+NotImplementedError\b|(?:#|//)\s*(?:TODO|FIXME)\s*:?\s*(?:implement|add logic|handle)", re.IGNORECASE),
    ),
    StaticRule(
        "ai-narration-comment",
        "warn",
        "Cut chatty AI narration comments ('Here we...', 'In this step, we...'); explain why, not what.",
        re.compile(r"(?:#|//)\s*(?:Here we|Now we|In this (?:function|step|section),?\s+we|Let's)\b", re.IGNORECASE),
    ),
    StaticRule(
        "debug-console-leftover",
        "warn",
        "Remove leftover console.log debug statements before shipping.",
        re.compile(r"\bconsole\.log\s*\("),
    ),
)


def detect_profile(path: Path) -> str:
    """Infer prose profile from filename or parent directory."""
    name = path.name.lower()
    parts = {p.lower() for p in path.parts}
    if name == "commit_editmsg" or name.endswith(".commit"):
        return "commit"
    if name.endswith(".tex") or "manuscript" in name or "thesis" in name or "paper" in name:
        return "academic"
    if name in {"readme.md", "readme.id.md", "changelog.md", "contributing.md"} or "docs" in parts or "references" in parts:
        return "docs"
    return "blog"


def detect_mode(path: Path) -> str:
    """Infer audit mode from file extension."""
    ext = path.suffix.lower()
    if ext in UI_EXTS:
        return "ui"
    if ext in CODE_EXTS:
        return "code"
    return "prose"


def strip_non_prose(text: str) -> str:
    """Remove YAML frontmatter, fenced code, inline code, blockquotes, and URLs."""
    text = re.sub(r"\A---\s*\n[\s\S]*?\n---\s*\n", "", text)
    text = re.sub(r"```[\s\S]*?```", "", text)
    text = re.sub(r"`[^`\n]*`", "", text)
    text = re.sub(r"^\s*>.*$", "", text, flags=re.MULTILINE)
    text = re.sub(r"https?://\S+", "", text)
    return text


def compute_burstiness_cv(prose: str) -> float:
    """Return coefficient of variation (stdev / mean) of sentence word counts."""
    cleaned = re.sub(r"^#{1,6}\s+.*$", "", prose, flags=re.MULTILINE)
    sentences = [
        s.strip()
        for s in re.split(r"(?<=[.!?])\s+|\n\s*\n", cleaned)
        if len(s.split()) >= 3
    ]
    if len(sentences) < 4:
        return 1.0
    lengths = [len(s.split()) for s in sentences]
    mean_len = statistics.mean(lengths)
    if mean_len == 0:
        return 1.0
    return statistics.stdev(lengths) / mean_len


def line_number_for_offset(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def audit_prose(path: Path, text: str, profile: str) -> dict:
    """Audit a prose file and return a 0-100 slop score plus pattern findings."""
    prose = strip_non_prose(text)
    word_count = max(len(prose.split()), 1)
    findings: list[dict] = []
    weighted_hits = 0.0

    for pat in PROSE_PATTERNS:
        w = pat.weight_for(profile)
        if w <= 0:
            continue
        matches = list(pat.regex.finditer(prose))
        if not matches:
            continue
        weighted_hits += len(matches) * w
        for m in matches[:3]:
            findings.append(
                {
                    "pattern": pat.name,
                    "pattern_id": pat.pid,
                    "line": line_number_for_offset(prose, m.start()),
                    "excerpt": m.group(0).strip(),
                    "weight": round(w, 2),
                }
            )

    burstiness_cv = round(compute_burstiness_cv(prose), 3)
    burstiness_penalty = 8.0 if burstiness_cv < 0.35 else 0.0
    if burstiness_penalty > 0:
        findings.append(
            {
                "pattern": "low_burstiness",
                "pattern_id": 99,
                "line": 1,
                "excerpt": f"sentence_cv={burstiness_cv} (< 0.35 uniform cadence)",
                "weight": 8.0,
            }
        )

    density_score = (weighted_hits / max(word_count / 100.0, 1.0)) * 14.0
    score = min(100, round(density_score + burstiness_penalty))

    verdict = (
        "clean"
        if score <= 20
        else "mild_residue"
        if score <= 40
        else "obvious_slop"
        if score <= 60
        else "heavy_slop"
    )

    return {
        "file": str(path),
        "mode": "prose",
        "profile": profile,
        "words": word_count,
        "score": score,
        "verdict": verdict,
        "burstiness_cv": burstiness_cv,
        "findings": findings,
    }


def _scan_static_rules(path: Path, text: str, rules: tuple[StaticRule, ...], mode: str) -> dict:
    findings: list[dict] = []
    for rule in rules:
        for m in rule.regex.finditer(text):
            findings.append(
                {
                    "rule": rule.rule_id,
                    "severity": rule.severity,
                    "line": line_number_for_offset(text, m.start()),
                    "excerpt": m.group(0).strip().replace("\n", " ")[:80],
                    "message": rule.message,
                }
            )

    if mode == "ui" and path.suffix.lower() in {".css", ".scss"}:
        has_animation = bool(re.search(r"(@keyframes\b|animation\s*:)", text))
        if has_animation and "prefers-reduced-motion" not in text:
            findings.append(
                {
                    "rule": "missing-reduced-motion",
                    "severity": "error",
                    "line": 1,
                    "excerpt": "animation/@keyframes without prefers-reduced-motion",
                    "message": "Add @media (prefers-reduced-motion: reduce) when defining CSS animations.",
                }
            )

    return {
        "file": str(path),
        "mode": mode,
        "errors": sum(1 for f in findings if f["severity"] == "error"),
        "warnings": sum(1 for f in findings if f["severity"] == "warn"),
        "findings": findings,
    }


def audit_ui(path: Path, text: str) -> dict:
    """Audit a frontend file for UI slop patterns and missing reduced-motion guards."""
    return _scan_static_rules(path, text, UI_RULES, "ui")


def audit_code(path: Path, text: str) -> dict:
    """Audit a source code file for LLM coding slop patterns."""
    return _scan_static_rules(path, text, CODE_RULES, "code")


def iter_target_files(paths: Iterable[str], mode: str) -> list[Path]:
    """Collect matching files from paths, skipping build/vendor directories."""
    allowed_map = {
        "prose": PROSE_EXTS,
        "ui": UI_EXTS,
        "code": CODE_EXTS,
        "auto": PROSE_EXTS | UI_EXTS | CODE_EXTS,
    }
    allowed_exts = allowed_map[mode]
    collected: list[Path] = []

    for raw in paths:
        p = Path(raw)
        if not p.exists():
            raise FileNotFoundError(f"Target path not found: {raw}")
        if p.is_file():
            collected.append(p)
            continue
        for child in sorted(p.rglob("*")):
            if any(part in SKIP_DIRS for part in child.parts):
                continue
            if child.is_file() and child.suffix.lower() in allowed_exts:
                collected.append(child)
    return collected


def run_audit(
    targets: list[str],
    mode: str = "auto",
    profile: str | None = None,
    max_score: int = 25,
) -> tuple[list[dict], bool]:
    """Run audit across targets and return (results, passed)."""
    files = iter_target_files(targets, mode)
    results: list[dict] = []
    passed = True

    for f in files:
        text = f.read_text(encoding="utf-8", errors="replace")
        file_mode = detect_mode(f) if mode == "auto" else mode
        if file_mode == "ui":
            res = audit_ui(f, text)
            if res["errors"] > 0:
                passed = False
        elif file_mode == "code":
            res = audit_code(f, text)
            if res["errors"] > 0:
                passed = False
        else:
            prof = profile or detect_profile(f)
            res = audit_prose(f, text, prof)
            if res["score"] > max_score:
                passed = False
        results.append(res)

    return results, passed


def print_github_annotations(results: list[dict], max_score: int) -> None:
    """Print GitHub Actions workflow annotations."""
    for res in results:
        if res["mode"] == "prose":
            if res["score"] > max_score:
                print(
                    f"::error file={res['file']},line=1::"
                    f"Prose slop score {res['score']}/100 exceeds threshold {max_score} ({res['verdict']})."
                )
            for f in res["findings"][:5]:
                print(f"::warning file={res['file']},line={f['line']}::[{f['pattern']}] {f['excerpt']}")
        else:
            for f in res["findings"]:
                level = "error" if f["severity"] == "error" else "warning"
                print(f"::{level} file={res['file']},line={f['line']}::[{f['rule']}] {f['message']}")


def print_human_report(results: list[dict], max_score: int) -> None:
    """Render concise terminal report."""
    for res in results:
        if res["mode"] == "prose":
            print(
                f"[PROSE:{res['profile']}] {res['file']} -> "
                f"score={res['score']}/100 ({res['verdict']}, cv={res['burstiness_cv']}, words={res['words']})"
            )
            for f in res["findings"][:8]:
                print(f"  L{f['line']} [{f['pattern']}] {f['excerpt']}")
        else:
            tag = res["mode"].upper()
            print(f"[{tag}] {res['file']} -> errors={res['errors']}, warnings={res['warnings']}")
            for f in res["findings"][:8]:
                print(f"  L{f['line']} ({f['severity']}) [{f['rule']}] {f['message']}")
    if not results:
        print("No matching prose, UI, or code files found.")
    else:
        print(f"\nThreshold: prose <= {max_score}/100, UI/code errors == 0.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit prose, UI, and code files for AI slop.")
    parser.add_argument("targets", nargs="+", help="Files or directories to audit")
    parser.add_argument("--mode", choices=["auto", "prose", "ui", "code"], default="auto")
    parser.add_argument("--profile", choices=["blog", "docs", "academic", "commit"], default=None)
    parser.add_argument("--max-score", type=int, default=25, help="Max allowed prose slop score (default: 25)")
    parser.add_argument("--json", action="store_true", help="Output JSON report")
    parser.add_argument("--github", action="store_true", help="Output GitHub Actions annotations")
    parser.add_argument("--strict", action="store_true", help="Exit 2 when any file exceeds threshold")
    args = parser.parse_args(argv)

    try:
        results, passed = run_audit(
            args.targets,
            mode=args.mode,
            profile=args.profile,
            max_score=args.max_score,
        )
    except FileNotFoundError as exc:
        print(str(exc), file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps({"passed": passed, "results": results}, indent=2))
    elif args.github:
        print_github_annotations(results, args.max_score)
    else:
        print_human_report(results, args.max_score)

    if args.strict and not passed:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
