# Changelog

Notable changes to `unslop` are recorded here. Versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

### Changed

- Reworded the tagline to "removes AI slop" across the README, `SKILL.md`, `unslop-prompt.md`, prose playbook, contributing guide, and banner assets, and refreshed the hero banner version chip to v1.2.0.

### Added

- Zero-dependency stdio MCP server (`skills/unslop/scripts/unslop_mcp.py`) exposing one `audit` tool that returns the JSON report, with setup examples in both READMEs and unit tests.
- Second-model-family benchmark (`benchmarks/v1.1.0-gemini/`) for v1.1.0 with `gemini-flash-lite`, saved outputs, and a results summary linked from both READMEs.
- Code audit rule `elided-code` flags placeholder comments such as `// ... existing code ...` and `# ... rest of the file ...` that leave generated code unfinished.
- 20-second terminal demo GIF (`assets/audit-demo.gif`) showing a strict 92/100 failure on a slop release note and a 0/100 clean pass after rewrite, embedded near the top of both READMEs.
- `--against` compares a revised prose file with its original and reports missing numeric quantities, inline code, URLs, CLI flags, and changes in negation count across all report formats. Strict mode fails on missing anchors or a reduced negation count.

### Fixed

- Expanded the `chatbot_artifacts` prose check to flag `Certainly! Here's the updated...` preambles and `As an AI language model...` disclaimers.

## [1.2.0] - 2026-12-24

### Added

- SARIF 2.1.0 output via `--sarif` for prose, UI, and code findings, including rule metadata and code-scanning upload docs in both READMEs.
- Spanish (`--lang=es`) and Chinese (`--lang=zh`) prose pattern sets with 12 lexical checks each, shared formatting checks, clean and slop tests, and matching reference and paste-prompt sections.
- UI audit rules for purple-blue gradients inside Tailwind v4 `@theme` blocks, `font-sans` paired with an unloaded Inter font, and decorative `animate-pulse` dots next to static labels.
- UI audit rule `clickable-div` flags `<div>` elements with click handlers but no `role` or `tabIndex`, nudging toward native buttons or keyboard-accessible controls.
- `unslop-prompt.md`, a single paste-ready prompt that bundles `SKILL.md` and all four playbooks for use in any chat without installing anything. Both READMEs now link it from the no-terminal callout.
- Dark hero banner `assets/hero-banner.png` at the top of both READMEs, also used as `assets/social-preview.png`. The animated before-and-after SVG now sits in the `What changes` section.
- Code audit rule `type-suppression-shortcut` flags TypeScript suppression comments and any-casts; UI playbook adds a no-placebo-controls rule. Both mirrored in `unslop-prompt.md`.
- Code audit rule `chained-type-assertion` flags `as unknown as T` double assertions while allowing `as const`.
- Account growth plan in `launch/account-growth.md`: 5-achievement path, profile polish checklist, and follower checkpoints from 2026-12-19 to 2027-01-13.
- skills.sh listing badge in both READMEs.
- README sections on scope limits, comparison with related prose and UI skills, and FAQ.
- CI test matrix for Python 3.9, 3.11, and 3.13, plus a weekly schedule and manual dispatch trigger.
- Dated competitive landscape snapshot in `launch/competitive-landscape.md`.
- Live 100-star tracker in `launch/100-stars-in-30-days.md` with measured baseline, conversion math, dated checkpoints, channel board, and log tables.
- Daily log template in `launch/daily-log.md` covering 2026-12-18 to 2027-01-13 for the scheduled daily repo check.
- Daily competitive watch in `launch/competitive-watch.md`: rival scan queries, feature scoreboard, and rules for closing gaps.

### Changed

- Both READMEs now open with a four-point feature summary, document Spanish, Chinese, and SARIF usage, and describe code-scanning upload with `github/codeql-action/upload-sarif@v4`.
- Expanded contributing guidance with a working local self-audit command, a link to the good first issue label, and instructions for adding language pattern sets.
- Recorded the skills.sh listing and directory eligibility notes in the launch kit.
- Recorded the merged awesome-ai-plugins and awesome-antigravity-plugins listings, and added a "Listed in" line to both READMEs.

### Fixed

- Directory audits no longer skip every file when a parent path contains a skipped folder name such as `build` or `dist`; skipped folders are now matched only inside the audited directory.
- Corrected the stale test count in the README completion example (15/15 to 18/18) and in the launch checklist (15 to 18 tests).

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

[1.2.0]: https://github.com/seira-14/unslop/releases/tag/v1.2.0
[1.1.0]: https://github.com/seira-14/unslop/releases/tag/v1.1.0
