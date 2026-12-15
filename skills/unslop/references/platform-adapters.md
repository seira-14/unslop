# Platform Adapters & Installation

`unslop` follows the open `agentskills.io` `SKILL.md` format and includes harness root files (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursor/rules/unslop.mdc`, `.claude-plugin/plugin.json`).

## Universal Install (Recommended)

Via `skills` CLI (supports Claude Code, Cursor, Codex, Antigravity, OpenCode, Windsurf):

```bash
npx skills add seira-14/unslop
```

Or via the bundled zero-dependency Python installer:

```bash
git clone https://github.com/seira-14/unslop.git
cd unslop
python skills/unslop/scripts/install.py --target all
```

## Target Paths by AI Harness

| Harness | Global Skill Path | Project-Local Path | Root Rule File |
|---|---|---|---|
| **Claude Code** | `~/.claude/skills/unslop/` | `.claude/skills/unslop/` | `CLAUDE.md` |
| **Google Antigravity** | `~/.gemini/config/skills/unslop/` | `.agents/skills/unslop/` | `GEMINI.md` / `AGENTS.md` |
| **OpenAI Codex CLI** | `~/.codex/skills/unslop/` | `.agents/skills/unslop/` | `AGENTS.md` |
| **Gemini CLI** | `~/.gemini/skills/unslop/` | `.agents/skills/unslop/` | `GEMINI.md` |
| **Cursor** | `~/.cursor/skills/unslop/` | `.cursor/rules/unslop.mdc` | `.cursor/rules/unslop.mdc` |
| **OpenCode** | `~/.config/opencode/skills/unslop/` | `.agents/skills/unslop/` | `AGENTS.md` |

## Wiring CI or Pre-Commit Quality Gates

Run `unslop_audit.py` in CI or locally before shipping:

```bash
# Audit documentation & markdown prose
python skills/unslop/scripts/unslop_audit.py --profile=docs --strict README.md docs/

# Audit frontend source files for UI slop
python skills/unslop/scripts/unslop_audit.py --mode=ui --strict src/
```
