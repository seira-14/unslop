# Changelog

Notable changes to `unslop` are recorded here. Versions follow [Semantic Versioning](https://semver.org/).

## [1.1.0] - 2026-12-15

First tagged release.

### Added

- Unified `skills/unslop/SKILL.md` router with five reference playbooks: `prose-humanizer.md`, `ui-craft.md`, `code-discipline.md`, `truth-and-anti-sycophancy.md`, and `platform-adapters.md`.
- Zero-dependency Python auditor (`skills/unslop/scripts/unslop_audit.py`) for prose, UI markup, and source code, with `--strict`, `--json`, `--github`, `--profile`, `--mode`, and `--lang` options.
- Indonesian prose pattern set via `--lang=id`: 12 lexical checks for clichés such as "Di era digital yang serba cepat ini" and "Bukan sekadar X, melainkan Y", plus the shared formatting checks, with unit and CLI tests.
- Six defense layers: root rule files (`CLAUDE.md`, `AGENTS.md`, `GEMINI.md`), Cursor rule, skill, post-write hook, reviewer subagent, and audit CLI.
- Cross-platform installer (`skills/unslop/scripts/install.py`) for Claude Code, Google Antigravity, Cursor, OpenAI Codex, Gemini CLI, OpenCode, and project-local installs.
- Claude Code plugin marketplace manifests in `.claude-plugin/`.
- Benchmark v1.1.0: five eval prompts, saved baseline and unslop outputs, and `benchmarks/score_outputs.py` to re-score them without an API key.
- Community files: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, issue templates, and a pull request template.
- GitHub Actions CI that runs unit tests, audits the repository's own docs and scripts, and checks the installer dry run.
- Launch kit in `launch/` with social copy and a 30-day distribution plan.

### Fixed

- Aligned `.claude-plugin/plugin.json` and `.claude-plugin/marketplace.json` versions with `SKILL.md`.
- Corrected the auditor description in docs and docstring: it runs 29 regex checks drawn from the 38-pattern catalogue, not 38 regex checks.

[1.1.0]: https://github.com/seira-14/unslop/releases/tag/v1.1.0
