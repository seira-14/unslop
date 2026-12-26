# unslop v1.1.0

First tagged release. `unslop` is one skill that removes AI slop from prose, UI, code, and agent replies, backed by a deterministic Python auditor and five active layers around it.

## Install

```bash
npx skills add seira-14/unslop
```

Or install across harnesses with Python (zero external dependencies, Windows, macOS, and Linux):

```bash
git clone https://github.com/seira-14/unslop.git
cd unslop
python skills/unslop/scripts/install.py --target auto
```

## Highlights

- **One skill, five playbooks**: `SKILL.md` routes to `prose-humanizer.md`, `ui-craft.md`, `code-discipline.md`, `truth-and-anti-sycophancy.md`, and `platform-adapters.md`.
- **Zero-dependency auditor**: `unslop_audit.py` scores prose on a 0-100 scale using 29 weighted regex checks drawn from the 38-pattern catalogue, profile multipliers (`blog`, `docs`, `academic`, `commit`), and a sentence burstiness penalty. It also checks UI markup and source code. Supports `--strict`, `--json`, `--github`, `--profile`, `--mode`, and `--lang`.
- **Indonesian prose pattern set**: `--lang=id` swaps the English lexical checks for 12 common Indonesian AI clichés (such as "Di era digital yang serba cepat ini" and "Bukan sekadar X, melainkan Y") and keeps the language-neutral formatting checks. Covered by unit and CLI tests.
- **Six defense layers**: root rule files (`CLAUDE.md`, `AGENTS.md`, `GEMINI.md`), a Cursor rule, the unified skill, a cross-platform post-write hook, a reviewer subagent, and the audit CLI.
- **Installer and plugin manifest**: installs to Claude Code, Google Antigravity, Cursor, OpenAI Codex, Gemini CLI, OpenCode, or a project-local folder. Claude Code marketplace files are in `.claude-plugin/`.
- **Reproducible benchmark**: five prompts from `eval-prompts.json`, saved baseline and unslop outputs under `benchmarks/v1.1.0/`, and `benchmarks/score_outputs.py` to reprint the score table without an API key. The saved run is a smoke test (n=1 per prompt). Four of five baseline answers already passed the lexical audit, so the only score change was 3/100 to 0/100 on `truth-anti-sycophancy` from a single em dash. Both Python outputs passed 4 unit tests each.
- **Community and CI**: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, issue templates, a pull request template, and GitHub Actions CI running 15 unit tests, repository self-audits, and an installer dry run.

## Fixed

- Aligned `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` versions with `SKILL.md` at `1.1.0`.
- Corrected the auditor description in docs and docstring: 29 regex checks drawn from the 38-pattern catalogue, not 38 regex checks.

## Links

- Repository: https://github.com/seira-14/unslop
- Changelog: https://github.com/seira-14/unslop/blob/main/CHANGELOG.md
- Benchmark methodology and outputs: https://github.com/seira-14/unslop/tree/main/benchmarks/v1.1.0
- Contributing: https://github.com/seira-14/unslop/blob/main/CONTRIBUTING.md
