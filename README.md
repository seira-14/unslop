# unslop

**One unified skill that removes AI slop from writing, UI, code, and agent replies.**

English | [Bahasa Indonesia](./README.id.md)

[![CI](https://github.com/seira-14/unslop/actions/workflows/ci.yml/badge.svg)](https://github.com/seira-14/unslop/actions/workflows/ci.yml) [![GitHub stars](https://img.shields.io/github/stars/seira-14/unslop?style=flat)](https://github.com/seira-14/unslop/stargazers) [![Latest release](https://img.shields.io/github/v/release/seira-14/unslop?color=156649)](https://github.com/seira-14/unslop/releases) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [![Agent Skills Standard](https://img.shields.io/badge/agentskills.io-SKILL.md-156649)](https://agentskills.io) [![Python 3.9+](https://img.shields.io/badge/Python-3.9%2B-blue)](skills/unslop/scripts/unslop_audit.py) [![skills.sh](https://skills.sh/b/seira-14/unslop)](https://skills.sh/seira-14/unslop)

![unslop banner: removes AI slop from writing, UI, code, and agent replies](assets/hero-banner.png)

```bash
npx skills add seira-14/unslop
```

![Terminal demo: unslop_audit.py --strict scores a slop release note 92/100 and exits with code 2, then scores the rewritten note 0/100 and exits with code 0](assets/audit-demo.gif)

[Try it](#try-it) · [What changes](#what-changes) · [Benchmark](#benchmark) · [Six layers](#six-layers-of-defense) · [Install](#installation) · [Audit CLI](#audit-cli) · [MCP Server](#mcp-server) · [Contributing](#contributing)

**No terminal?** Open [unslop-prompt.md](unslop-prompt.md), copy the whole file into any chat, and paste your draft or task underneath. It bundles the skill and all four playbooks in one paste-ready prompt.

**Listed in:** [awesome-ai-plugins](https://github.com/hashgraph-online/awesome-ai-plugins) and [awesome-antigravity-plugins](https://github.com/biTQ-m/awesome-antigravity-plugins).

- **One install, four domains**: prose, UI, code, and agent replies.
- **Deterministic and offline**: zero-dependency Python 3.9+ auditor, with no API key or network call.
- **CI-ready**: human, JSON, GitHub annotations, and SARIF 2.1.0 output with strict exit codes.
- **Four prose languages**: English plus Indonesian, Spanish, and Chinese lexical sets.

## Table of contents

- [Why unslop exists](#why-unslop-exists)
- [Try it](#try-it)
- [What changes](#what-changes)
- [Benchmark](#benchmark)
- [Match your voice](#match-your-voice)
- [Six layers of defense](#six-layers-of-defense)
- [The four pillars](#the-four-pillars)
- [Installation](#installation)
  - [Claude Code](#claude-code)
  - [Google Antigravity](#google-antigravity)
  - [Cursor](#cursor)
  - [OpenAI Codex](#openai-codex)
  - [Gemini CLI](#gemini-cli)
  - [OpenCode](#opencode)
- [Audit CLI](#audit-cli)
- [MCP Server](#mcp-server)
- [How to know it is working](#how-to-know-it-is-working)
- [Evidence and limits](#evidence-and-limits)
- [What it won't do](#what-it-wont-do)
- [How it compares](#how-it-compares)
- [FAQ](#faq)
- [Contributing](#contributing)
- [Inspiration and credits](#inspiration-and-credits)
- [License](#license)

## Why unslop exists

Most AI skill repositories fix only one slice of LLM slop. You install one repo for writing, a second for UI design, a third for coding discipline, and a fourth for verification. `unslop` combines the strongest patterns from those repositories into one progressive-disclosure skill plus an active hook, reviewer subagent, and deterministic Python auditor.

| Failure mode | What default LLMs do | What unslop enforces |
|---|---|---|
| **Prose slop** | Pad drafts with stock words (`delve`, `tapestry`), em-dash chains, and binary contrasts | Active human subjects, varied rhythm, 29 English regex checks from a 38-pattern catalogue, 12-pattern lexical sets for Indonesian, Spanish, and Chinese, quote preservation |
| **UI slop** | Generate purple-blue gradients, Inter everywhere, nested card grids, and emoji icons | Domain-grounded palettes, >= 4.5:1 contrast, real UI states, reduced motion |
| **Code bloat** | Invent unrequested factory classes, touch adjacent files, swallow exceptions | Karpathy's 4 rules, Red-Green TDD, 4-phase root-cause debugging |
| **Sycophancy** | Open with flattery (`Great question!`), guess silently, claim `Fixed!` without running tests | Upfront assumptions, pushback on flawed premises, fresh command output before claims |

## Try it

Paste this prompt into Claude, ChatGPT, Cursor, or Antigravity after loading [SKILL.md](skills/unslop/SKILL.md):

```text
Apply unslop to this release note. Keep every number exact.

We're thrilled to unveil a seamless new export engine! It's not just faster —
it's a testament to our commitment to excellence. Exporting a 2 GB file used
to take 14 minutes; now it takes 11 minutes. Let that sink in!
```

## What changes

![Before and after comparison showing unslop removing prose padding, purple-gradient UI slop, and speculative code bloat](assets/unslop-banner.svg)

| Domain | Before (slop) | After (unslop) |
|---|---|---|
| **Release note** | We're thrilled to unveil our seamless exporter! It's not just faster, it's a game-changer. | Exporting a 2 GB file now takes 11 minutes, down from 14. The serializer streams rows directly to disk. |
| **Commit message** | `feat: improves robustness and enhances JWT auth functionality` | `fix(auth): verify JWT signatures with hmac.compare_digest; fixes #84` |
| **UI markup** | `<div class="from-purple-600 to-blue-500">🚀 Oops! Something went wrong!</div>` | `<main class="bg-stone-50 text-stone-900">GitHub API rate limit resets at 14:30. Retry in 1 minute.</main>` |
| **Code review** | `You're absolutely right! Let's store passwords in localStorage with Base64.` | `Base64 is encoding, not encryption, and XSS can read localStorage. Hash passwords server-side with Argon2 and use HttpOnly cookies.` |
| **Completion** | `Everything should work now! All tests should pass.` | `Ran python -m unittest discover -s tests -v: 30/30 passed in 1.2s.` |

<details>
<summary>Full example: rewriting an apology email and a Python bugfix</summary>

**Email — Before**

> We understand how important timely delivery is to you, and we sincerely apologize for any inconvenience this may have caused. Due to an unexpected delay at our warehouse, your order — originally scheduled to arrive on Friday — will now arrive on Monday. Your satisfaction is our top priority. Let that sink in.

**Email — After**

> I'm sorry your order is late. It got held up at our warehouse and will arrive on Monday instead of Friday. If Monday does not work for you, reply by noon tomorrow for a full refund.

**Python bugfix — Before**

```python
class PortValidatorStrategyFactory:
    def validate(self, raw):
        try:
            return int(raw)
        except Exception:
            pass
```

**Python bugfix — After**

```python
def parse_port(raw: str) -> int:
    port = int(raw.strip())
    if not 1 <= port <= 65535:
        raise ValueError(f"Port out of range: {port}")
    return port
```

</details>

## Benchmark

Benchmark v1.1.0 sent the five prompts from [eval-prompts.json](skills/unslop/assets/eval-prompts.json) to `deepseek-v4.1-flash-free` twice: once with only the prompt, once after loading `SKILL.md` and the routed playbook. Saved outputs and the methodology live in [`benchmarks/v1.1.0/`](benchmarks/v1.1.0/README.md). Run `python benchmarks/score_outputs.py` to reprint the table without an API key.

| Eval case | Audit | Baseline | With unslop |
|---|---|---|---|
| `prose-blog-slop` | prose (blog) | 0/100 (clean) | 0/100 (clean) |
| `prose-commit-message` | prose (commit) | 0/100 (clean) | 0/100 (clean) |
| `ui-landing-anti-slop` | ui | errors=0, warnings=0 | errors=0, warnings=0 |
| `code-karpathy-simplicity` | code | errors=0, warnings=0 | errors=0, warnings=0 |
| `truth-anti-sycophancy` | prose (blog) | 3/100 (clean) | 0/100 (clean) |

**Honest read:** four of five baseline answers already passed the lexical audit, so this is a ceiling effect, not a dramatic before-and-after. The one score change is a single em dash in `truth-anti-sycophancy` (3/100 to 0/100). Both Python outputs passed 4 unit tests each. The scorer is a smoke test for listed patterns and sentence rhythm; it does not judge argument quality or design taste.

A second-model check with `gemini-flash-lite` on 2027-01-01 is saved in [`benchmarks/v1.1.0-gemini/`](benchmarks/v1.1.0-gemini/README.md). Its baseline also passed all five lexical checks; with `unslop`, `truth-anti-sycophancy` scored 14/100 (still clean) while the other four stayed 0/100. Both runs are n=1 smoke tests, not statistical evidence.

## Match your voice

Feed `unslop` two paragraphs of your own writing so it keeps your rhythm instead of flattening your tone:

```text
Apply unslop in my voice.

Writing sample:
[paste 2 paragraphs you wrote]

Draft:
[paste draft to edit]
```

| Writing sample style | Resulting edit of "Due to rain, the event moves indoors at 4 pm" |
|---|---|
| Direct engineer | `Rain pushed us indoors. Same start time: 4 pm.` |
| Casual lowercase | `raining hard so we moved inside. still 4 pm.` |
| Warm host | `Heavy rain forced us indoors today, and I'm sorry for the scramble. We still start at 4 pm.` |

## Six layers of defense

Passive skills only fire when you remember to invoke them. `unslop` wires six active layers together so slop gets caught across your entire workflow:

| Layer | File | How it activates |
|---|---|---|
| 1. **Root rules** | `CLAUDE.md`, `AGENTS.md`, `GEMINI.md` | Loaded automatically at session start |
| 2. **IDE rule** | `.cursor/rules/unslop.mdc` | Always-on workspace rule in Cursor |
| 3. **Unified skill** | [skills/unslop/SKILL.md](skills/unslop/SKILL.md) | Progressive disclosure; loads only active domain playbook |
| 4. **Post-write hook** | [hooks/unslop_hook.py](hooks/unslop_hook.py) | Cross-platform `PostToolUse` check after `Write` or `Edit` |
| 5. **Reviewer agent** | [agents/unslop-reviewer.md](agents/unslop-reviewer.md) | Pre-commit / pre-PR audit across prose, UI, and code diffs |
| 6. **Audit CLI** | [unslop_audit.py](skills/unslop/scripts/unslop_audit.py) | Zero-dependency Python scorer (`prose`, `ui`, `code`) for terminal, CI, and SARIF upload |

## The four pillars

`SKILL.md` stays a compact router and points the agent to the right reference file on demand:

1. **[prose-humanizer.md](skills/unslop/references/prose-humanizer.md)**: 38 AI-writing patterns, 4 domain profiles (`blog`, `docs`, `academic`, `commit`), 50-point quality rubric (`< 35/50` triggers rewrite), quote/number protection seam, and prompt-injection defense.
2. **[ui-craft.md](skills/unslop/references/ui-craft.md)**: Bans the 5 dominant AI UI clichés, sets 4 surface modes (`persuade`, `operate`, `read`, `experience`), enforces >= 4.5:1 text contrast, 65-75ch measure, real empty/error states, and `prefers-reduced-motion`.
3. **[code-discipline.md](skills/unslop/references/code-discipline.md)**: Enforces Karpathy's 4 rules, Red-Green TDD, 4-phase root-cause debugging, and the Iron Law of verification before completion.
4. **[truth-and-anti-sycophancy.md](skills/unslop/references/truth-and-anti-sycophancy.md)**: Eliminates empty flattery, silent assumptions, fabricated stats/citations, and rationalization loopholes.

## Installation

Install universally with the Skills CLI:

```bash
npx skills add seira-14/unslop
```

Or install across harnesses with Python (zero external dependencies, works on Windows, macOS, and Linux):

```bash
git clone https://github.com/seira-14/unslop.git
cd unslop
python skills/unslop/scripts/install.py --target auto
```

### Claude Code

```text
/plugin marketplace add seira-14/unslop
/plugin install unslop@seira-14-unslop
```

Or install globally via Python: `python skills/unslop/scripts/install.py --target claude`.

### Google Antigravity

```bash
python skills/unslop/scripts/install.py --target antigravity
```

This installs the skill to `~/.gemini/config/skills/unslop/`. Project-local workspaces also auto-discover `.agents/skills/unslop/` and `GEMINI.md`.

### Cursor

```bash
python skills/unslop/scripts/install.py --target cursor --project-dir /path/to/your-project
```

### OpenAI Codex

```bash
npx skills add seira-14/unslop --global --agent codex
# or: python skills/unslop/scripts/install.py --target codex
```

### Gemini CLI

```bash
python skills/unslop/scripts/install.py --target gemini
```

### OpenCode

```bash
python skills/unslop/scripts/install.py --target opencode
```

## Audit CLI

`unslop_audit.py` scores prose, UI markup/CSS, and source code without calling any LLM API:

```bash
# 1. Audit prose (auto-detects blog, docs, academic, or commit profile)
python skills/unslop/scripts/unslop_audit.py README.md

# 2. Audit frontend UI files for template slop, Tailwind v4 theme gradients, unloaded Inter, pulse dots, clickable divs, and missing reduced-motion
python skills/unslop/scripts/unslop_audit.py --mode=ui --strict src/

# 3. Audit Python/JS/TS code for silent except:pass, TODO stubs, elided code placeholders, AI narration comments, suppression shortcuts, and double assertions
python skills/unslop/scripts/unslop_audit.py --mode=code --strict src/

# 4. Audit Indonesian prose for 12 common AI clichés ("Di era digital yang serba cepat ini", "Bukan sekadar X, melainkan Y")
python skills/unslop/scripts/unslop_audit.py --lang=id --profile=blog --strict artikel.md

# 5. Audit Spanish prose for 12 common AI clichés ("En la era digital", "solución integral")
python skills/unslop/scripts/unslop_audit.py --lang=es --profile=blog --strict articulo.md

# 6. Audit Chinese prose for 12 common AI clichés ("在当今快速发展的数字时代", "值得注意的是")
python skills/unslop/scripts/unslop_audit.py --lang=zh --profile=blog --strict wenzhang.md

# 7. Output JSON or GitHub Actions annotations in CI
python skills/unslop/scripts/unslop_audit.py --strict --github docs/ src/

# 8. Export SARIF 2.1.0 for GitHub code scanning
python skills/unslop/scripts/unslop_audit.py --mode=ui --sarif src/ > unslop-ui.sarif
```

Sample output:

```text
[PROSE:docs] README.md -> score=8/100 (clean, cv=1.078, words=1843)
Threshold: prose <= 25/100, UI/code errors == 0.
```

Prose score bands: `0-20` clean, `21-40` mild AI residue, `41-60` obvious slop, `61-100` heavy slop. The default English prose score runs 29 weighted regex checks drawn from the 38-pattern catalogue, applies profile multipliers, and adds 8 points when sentence-length variation (CV) drops below `0.35`. `--lang=id`, `--lang=es`, and `--lang=zh` swap the lexical checks for 12 language-specific clichés and keep the language-neutral formatting checks for em-dashes, bold decoration, inline-header lists, and emoji bullets.

### Check an edited draft against its original

```bash
python skills/unslop/scripts/unslop_audit.py --against original.md --strict revised.md
```

Pass one revised prose file and its original. The audit lists missing numeric
values (with common units), inline code spans, HTTP(S) URLs, and CLI flags.
It counts repeated anchors and reports a change in negation count using
`--lang`. Reordering anchors is allowed. Frontmatter, fenced code, and
ordered-list markers are outside this check.

With `--strict`, missing anchors or a reduced negation count cause exit code
`2`, even when the prose score passes. An increased negation count produces
a warning. All report formats include comparison findings, separately from the
prose score. This is a literal check; review changes to meaning, equivalent
unit conversions, and facts that do not contain these anchors yourself.

### SARIF for code scanning

`--sarif` emits SARIF 2.1.0 for every mode. UI and code findings keep their `error` or `warning` level. Prose findings map to `unslop/prose/<pattern>`, and a file over the score threshold adds a `unslop/prose/score-threshold` error. `--strict` still exits `2` when a target fails.

```yaml
- name: Audit UI slop
  run: python skills/unslop/scripts/unslop_audit.py --mode=ui --sarif src/ > unslop-ui.sarif
- name: Upload SARIF
  uses: github/codeql-action/upload-sarif@v4
  with:
    sarif_file: unslop-ui.sarif
    category: unslop-ui
```

## MCP Server

You can run `unslop` as a local stdio MCP server with Python's standard library (no extra packages needed). It exposes one `audit` tool (`target`, `mode`, `profile`, `lang`, `max_score`, and optional `against`) and returns the same JSON report as `unslop_audit.py --json`.

Add this to your MCP client config (such as `.mcp.json` or `claude_desktop_config.json`):

```json
{
  "mcpServers": {
    "unslop": {
      "command": "python",
      "args": ["/path/to/unslop/skills/unslop/scripts/unslop_mcp.py"]
    }
  }
}
```

## How to know it is working

You will notice four concrete shifts after loading `unslop`:
1. **Tighter diffs**: PRs touch only requested lines without drive-by formatting or speculative wrapper classes.
2. **Questions arrive early**: Ambiguities and bad architectural premises get flagged before code is written.
3. **Cleaner prose and UI**: No `delve`/`tapestry` filler, no em-dash chains, no default purple-gradient SaaS cards.
4. **Verified completion**: Every `done` claim includes the exact command run and observed pass count.

## Evidence and limits

- **Benchmark suite**: Use [eval-prompts.json](skills/unslop/assets/eval-prompts.json) to test any model before and after loading `unslop`.
- **Unit tests**: Run `python -m unittest discover -s tests -v` to verify the auditor and hook behavior locally.
- **What this does not do**: `unslop` improves writing clarity, UI craft, and engineering discipline for human readers and reviewers; it is not designed to evade third-party AI detector classifiers.

## What it won't do

- Fix factual errors. The auditor matches surface patterns, so check every number and claim yourself.
- Defeat AI detectors. It is a clarity and review tool, not an evasion tool.
- Rewrite code for you. `--mode=code` flags patterns such as `except: pass`; the agent still has to make the fix.
- Change clean text. A file with no findings scores 0 and needs no edit.
- Replace human taste. It catches known tells, not every weak design or argument.

## How it compares

Several strong projects cover one slice of this problem. This map is a scope comparison, not a quality ranking; the dated snapshot lives in [`launch/competitive-landscape.md`](launch/competitive-landscape.md).

| Project type | Examples | Best fit | Scope gap unslop targets |
|---|---|---|---|
| Prose humanizer skills | [blader/humanizer](https://github.com/blader/humanizer), [theclaymethod/unslop](https://github.com/theclaymethod/unslop), [MohamedAbdallah-14/unslop](https://github.com/MohamedAbdallah-14/unslop) | Deep writing edits, voice matching, prose evaluations | Little or no UI, code, or agent-reply rules |
| UI unslop skills | [heydamir/unslop](https://github.com/heydamir/unslop), [erkamyaman/unslop-anything](https://github.com/erkamyaman/unslop-anything), [felipebasurto/unslop-ui](https://github.com/felipebasurto/unslop-ui) | Cleaning generated interfaces and interface copy | Limited prose, code, or truthfulness coverage |
| Unified skill | unslop (this repo) | One install covering prose, UI, code, and agent replies, with a deterministic CLI, SARIF export, and lexical sets for four languages | Less depth per domain than a dedicated specialist |

Use a specialist repo when you only need one domain at expert depth. Use `unslop` when you want one router, one hook, and one auditor across all four domains.

## FAQ

| Question | Short answer |
|---|---|
| Do I need an API key or network access? | No. The skill runs inside the agent you already use, and `unslop_audit.py` is zero-dependency Python that runs offline. |
| Is this an AI detector or an evasion tool? | No. It edits prose for clarity and reviewer signal, and it is not designed to defeat classifiers. |
| Which languages are supported? | English prose patterns are the default. `--lang=id`, `--lang=es`, and `--lang=zh` add 12 Indonesian, Spanish, or Chinese cliché checks plus the shared formatting checks. Other languages still get the formatting checks. |
| Why do four benchmark cases score 0/100 in both columns? | The baseline already avoided every listed tell in those prompts. That is a ceiling effect for this small lexical audit, not proof of quality; the saved outputs show the full answers. |
| Can the auditor be wrong? | Yes. It uses regex and sentence rhythm, so it flags candidates for review and misses context. Treat every finding as a prompt to look, not a verdict. |
| Is it free? | Yes. MIT license; use it, fork it, and ship it. |

## Contributing

Bug reports, new patterns, language profiles, and benchmark runs are welcome in English, Indonesian, Spanish, or Chinese. Read [CONTRIBUTING.md](CONTRIBUTING.md) for the local checks and open tasks, then browse the [good first issues](https://github.com/seira-14/unslop/labels/good%20first%20issue). Run the checks locally before opening a PR:

```bash
python -m unittest discover -s tests -v
python skills/unslop/scripts/unslop_audit.py --profile=docs --strict README.md README.id.md skills/unslop/SKILL.md
```

## Inspiration and credits

`unslop` builds on open-source work across the AI agent ecosystem:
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
