# Contributing to unslop

Thanks for helping make AI output less generic. Bug reports, new slop patterns, language profiles, and benchmark runs are all welcome. You can write issues and PRs in English or Bahasa Indonesia.

## Ground rules

This repo audits itself. Before you open a PR, run the checks below and keep your own prose free of hype, filler, and vague claims.

- Keep changes focused. One pattern, rule, or fix per PR.
- Add a test for every new detector and one clean sample that must not trigger it.
- Do not weaken existing rules or thresholds just to make a check pass.
- Never invent benchmark numbers, test counts, or command output.
- Keep the auditor dependency-free: standard library only, with SARIF built from plain dictionaries.

## Repository map

| Path | Purpose |
|---|---|
| `skills/unslop/SKILL.md` | Entry point loaded by agents; routes to one reference playbook |
| `unslop-prompt.md` | Single paste-ready prompt that bundles the skill and all four playbooks for chat use without install |
| `skills/unslop/references/` | Prose, UI, code, truth, and platform playbooks |
| `skills/unslop/scripts/unslop_audit.py` | Zero-dependency auditor for prose, UI, and code |
| `skills/unslop/scripts/unslop_mcp.py` | Zero-dependency stdio MCP server exposing the `audit` tool |
| `skills/unslop/scripts/install.py` | Cross-harness installer |
| `hooks/unslop_hook.py` | Post-write hook used by agent harnesses |
| `agents/unslop-reviewer.md` | Pre-ship reviewer subagent |
| `tests/test_unslop_audit.py` | Unit tests for the auditor and hook |
| `tests/test_unslop_mcp.py` | Unit tests for the MCP server schema and tool calls |
| `benchmarks/` | Saved model outputs and the script that re-scores them |

## Local setup

Python 3.9 or newer is the only requirement. There is nothing to install.

```bash
python -m unittest discover -s tests -v
python skills/unslop/scripts/unslop_audit.py --profile=docs --strict README.md README.id.md skills/unslop/SKILL.md
python skills/unslop/scripts/unslop_audit.py --mode=code --strict skills/unslop/scripts/ hooks/
python skills/unslop/scripts/install.py --target all --dry-run
```

CI runs these four commands on every push and pull request.

`unslop-prompt.md` is the hand-maintained paste mirror of `SKILL.md` and the four reference playbooks. When you change a rule, pattern, or playbook section, update the matching section there as well.

## Adding a prose pattern

1. Add a `ProsePattern` entry in `PROSE_PATTERNS` (English), `INDONESIAN_PROSE_PATTERNS` (`--lang=id`), `SPANISH_PROSE_PATTERNS` (`--lang=es`), or `CHINESE_PROSE_PATTERNS` (`--lang=zh`) inside `skills/unslop/scripts/unslop_audit.py`. Use the next free pattern id from the 38-pattern catalogue for English, or from the 101+, 201+, and 301+ ranges for Indonesian, Spanish, and Chinese. Pick a descriptive name, set a weight, and add profile carve-outs instead of dropping a legitimate rule.
2. Add a positive test to `tests/test_unslop_audit.py` and a clean sample that must score zero. Language tests pass `lang="id"`, `lang="es"`, or `lang="zh"` to `audit_prose`.
3. Update the catalogue in `skills/unslop/references/prose-humanizer.md` (section 4, 4b, 4c, or 4d) when you introduce a pattern that is not listed there yet.
4. Update the matching section in `unslop-prompt.md`, then run the self-audit commands above. A new pattern must not push `README.md`, `README.id.md`, or `SKILL.md` above the docs threshold.

Regex checks live in `PROSE_PATTERNS`, `INDONESIAN_PROSE_PATTERNS`, `SPANISH_PROSE_PATTERNS`, and `CHINESE_PROSE_PATTERNS`, selected by `prose_patterns_for(lang)`; the other catalogue entries stay prose guidance for the model.

## Adding a UI or code rule

1. Add a `StaticRule` to `UI_RULES` or `CODE_RULES` with a unique `rule_id`, a severity of `warn` or `error`, a short message that states the fix, and a regex.
2. Use `error` only for patterns that are wrong in every context, such as `except: pass` or purple-blue gradient classes.
3. Add a test that asserts the rule fires and a clean test proving the fix suggestion passes.

## Adding a benchmark run

Saved outputs live in `benchmarks/<version>/outputs/` and follow the naming scheme `<case-id>.<baseline|unslop>.<ext>`. Re-score them with:

```bash
python benchmarks/score_outputs.py
python benchmarks/score_outputs.py --json
```

Record the model name, date, and prompt version in `benchmarks/<version>/README.md`. Report single runs as single runs; do not present them as statistical proof.

## Good first issues

Small, self-contained tasks suitable for a first PR:

- Record a 20-second terminal GIF for the README that shows `unslop_audit.py` catching slop and passing after a rewrite.
- Add benchmark runs with other models and commit the outputs and scores.
- Add a new UI or code rule with a positive test and a clean sample that must not fire.
- Add a prose language profile for another language, using the Spanish or Chinese pattern set and tests as templates.

## Commit messages and PRs

Use a scope and a plain verb that names the change:

```text
feat(audit): add Indonesian prose pattern profile
fix(hook): skip files outside the project root
docs(readme): add v1.1.0 benchmark table
```

Fill in the pull request template, paste the exact test and audit output you observed, and link the issue it closes.

## Reporting bugs

Open an issue with the input file or snippet, the command you ran, the output you got, and the output you expected. Remove secrets and private text before posting.

## License

By contributing, you agree that your contributions are licensed under the [MIT License](LICENSE).
