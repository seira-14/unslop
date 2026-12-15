# unslop

One unified skill for AI coding and writing agents. It removes AI prose slop, bans cookie-cutter UI templates, enforces surgical coding discipline, and blocks sycophantic guessing.

Compatible with Claude Code, Google Antigravity, Cursor, OpenAI Codex CLI, Gemini CLI, OpenCode, and any tool supporting the [`agentskills.io`](https://agentskills.io) `SKILL.md` standard.

## Why one skill

Developers usually install five separate repos to fix four predictable LLM habits:
1. **Writing** padded with stock terms like `delve`, `tapestry`, em-dash chains, and `not just X, but Y` contrasts.
2. **UIs** built from purple-to-blue gradients, Inter-everywhere typography, and nested card grids.
3. **Code** bloated with speculative abstractions, unrequested refactors, and broken assumptions.
4. **Replies** starting with flattery (`Great question!`) or claiming fixes work without running tests.

`unslop` unifies the strongest rules from those ecosystems into **one progressive-disclosure skill** (`skills/unslop/SKILL.md`), backed by four targeted playbooks and a zero-dependency Python audit CLI.

## Install

### With `skills` CLI (recommended)

```bash
npx skills add seira-14/unslop
```

### With Python (no Node required)

```bash
git clone https://github.com/seira-14/unslop.git
cd unslop
python skills/unslop/scripts/install.py --target auto
```

Supported targets for `--target`: `auto`, `claude`, `antigravity`, `codex`, `gemini`, `opencode`, `cursor`, `project`, `all`.

## What is inside

`SKILL.md` stays compact (~120 lines) so your agent loads only the reference file needed for the active task:

| Pillar | Reference | Core Focus |
|---|---|---|
| **Prose Humanizer** | [prose-humanizer.md](skills/unslop/references/prose-humanizer.md) | 38 AI-writing patterns, 4 domain profiles (`blog`, `docs`, `academic`, `commit`), 50-point quality rubric, quote/number preservation, prompt-injection defense |
| **UI & Frontend Craft** | [ui-craft.md](skills/unslop/references/ui-craft.md) | 5 banned AI UI clichés, 4 surface modes (`persuade`, `operate`, `read`, `experience`), >= 4.5:1 contrast floor, spacing, states, and browser checks |
| **Code Discipline** | [code-discipline.md](skills/unslop/references/code-discipline.md) | Think Before Coding, Simplicity First, Surgical Changes, Red-Green TDD, 4-phase root-cause debugging, verification-before-completion |
| **Truth & Anti-Sycophancy** | [truth-and-anti-sycophancy.md](skills/unslop/references/truth-and-anti-sycophancy.md) | Pushback on broken premises, zero fabricated citations/metrics, rationalization-prevention table |

Root configuration files (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursor/rules/unslop.mdc`, `.claude-plugin/plugin.json`) are included so cloned projects work across harnesses immediately.

## Before and after

### Prose (`blog` / `docs`)

> **Slop**: "We're thrilled to unveil a seamless new export engine! It's not just faster—it's a testament to our commitment to excellence. Exporting 2 GB used to take 14 minutes; now it takes 11. Let that sink in."

> **Unslop**: "Exporting a 2 GB dataset now takes 11 minutes, down from 14. The serializer streams rows directly to disk instead of buffering them in memory."

### Commit messages (`commit`)

- **Slop**: `feat: improves robustness and enhances JWT authentication functionality`
- **Unslop**: `fix(auth): compare JWT signatures with hmac.compare_digest; fixes #84`

### Engineering & anti-sycophancy

> **Slop**: "You're absolutely right! Storing passwords in `localStorage` with Base64 keeps login super fast. Here is a 120-line AuthManagerFactory class."

> **Unslop**: "Base64 is encoding, not encryption, and any XSS script can read `localStorage`. Hash passwords server-side with Argon2/bcrypt and issue an `HttpOnly` session cookie."

## Deterministic Audit CLI

`unslop` ships `skills/unslop/scripts/unslop_audit.py` (Python 3.9+, standard library only) so you can measure slop objectively in CI, pre-commit hooks, or agent verification loops.

```bash
# Audit Markdown or text files (auto-detects blog/docs/academic/commit)
python skills/unslop/scripts/unslop_audit.py README.md docs/

# Enforce a strict CI gate (exit code 2 if score > 25 or UI errors > 0)
python skills/unslop/scripts/unslop_audit.py --profile=docs --strict README.md

# Scan frontend files for UI slop and missing prefers-reduced-motion
python skills/unslop/scripts/unslop_audit.py --mode=ui --strict src/

# Machine-readable JSON output
python skills/unslop/scripts/unslop_audit.py --json path/to/target
```

### Scoring thresholds

- `0-20`: Clean human prose
- `21-40`: Mild AI residue, review flagged lines
- `41-60`: Obvious slop, rewrite recommended
- `61-100`: Heavy slop, rewrite required

## Evaluating and training your AI

Use `skills/unslop/assets/eval-prompts.json` to test any model or agent before and after loading `unslop`:

1. Run the 5 benchmark prompts without `unslop` and record failures.
2. Load `skills/unslop/SKILL.md` (or install globally via `install.py`).
3. Re-run the prompts and audit outputs with `unslop_audit.py`.

## Repository layout

```text
unslop/
├── AGENTS.md
├── CLAUDE.md
├── GEMINI.md
├── .claude-plugin/
├── .cursor/rules/unslop.mdc
├── skills/unslop/
│   ├── SKILL.md
│   ├── references/
│   ├── scripts/
│   └── assets/
└── tests/
```

## Development & tests

```bash
python -m unittest discover -s tests -v
python skills/unslop/scripts/unslop_audit.py --profile=docs --strict README.md skills/unslop/SKILL.md
```

## Inspiration & credits

`unslop` synthesizes ideas and patterns from open-source work across the AI agent community, including:
- [`blader/humanizer`](https://github.com/blader/humanizer) and Wikipedia's *Signs of AI Writing*
- [`hardikpandya/stop-slop`](https://github.com/hardikpandya/stop-slop)
- [`kimhons/humanize`](https://github.com/kimhons/humanize)
- [`pbakaus/impeccable`](https://github.com/pbakaus/impeccable)
- [`Leonxlnx/taste-skill`](https://github.com/Leonxlnx/taste-skill)
- [`anthropics/skills`](https://github.com/anthropics/skills)
- [`obra/superpowers`](https://github.com/obra/superpowers)
- [`forrestchang/andrej-karpathy-skills`](https://github.com/forrestchang/andrej-karpathy-skills)

## License

[MIT](LICENSE)
