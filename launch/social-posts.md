# Launch copy for unslop v1.1.0

Copy, paste, and adjust the voice so it sounds like you. Attach `assets/social-preview.png` to X and LinkedIn posts. Reply to comments for the first 48 hours; that is where most stars and bug reports come from.

Links used below:

- Repo: https://github.com/seira-14/unslop
- Release: https://github.com/seira-14/unslop/releases/tag/v1.1.0
- Benchmark: https://github.com/seira-14/unslop/tree/main/benchmarks/v1.1.0
- Eval prompts: https://github.com/seira-14/unslop/blob/main/skills/unslop/assets/eval-prompts.json

## 1. X / Twitter thread (English)

**Post 1 (attach `assets/social-preview.png`)**

> Every new repo, I reinstalled the same anti-slop skills: one for writing, one for UI, one for code discipline, one for verification.
>
> So I merged the useful patterns into one skill and added a zero-dependency Python auditor.
>
> `npx skills add seira-14/unslop`

**Post 2**

> What it catches:
>
> Prose: "delve", "tapestry", "It's not just X, it's Y", em-dash chains, chatbot openers, flat sentence rhythm
> UI: purple-blue gradients, Inter everywhere, Lorem Ipsum, animations with no reduced-motion guard
> Code: `except: pass`, NotImplementedError stubs, AI narration comments

**Post 3**

> I ran the 5 prompts in eval-prompts.json through the same model with and without the skill, then scored the outputs with unslop_audit.py.
>
> Result: a ceiling effect. Baseline was already clean on blog 0/100, commit 0/100, UI 0 errors, and code 0 errors; only the truth prompt moved (3/100 to 0/100, one em dash). Saved outputs and scorer are in the repo.
>
> Single run, n=1, audited by a regex + burstiness script. It shows the direction, not a paper.

**Post 4**

> The auditor needs no API keys and no packages:
>
> `python skills/unslop/scripts/unslop_audit.py --strict README.md`
>
> Prose: 29 regex checks from a 38-pattern catalogue plus a sentence burstiness penalty (CV below 0.35 adds 8 points). `--lang=id` swaps in 12 Indonesian AI clichés.
> UI: 7 rules. Code: 4 rules. Exits non-zero in CI, supports --json and GitHub annotations.

**Post 5**

> It is not just a prompt. Six layers:
>
> 1. CLAUDE.md / AGENTS.md / GEMINI.md root rules
> 2. Cursor rule
> 3. SKILL.md routing to 4 playbooks (prose, UI, code, truth)
> 4. Post-write hook for Windows, macOS, and Linux
> 5. Reviewer subagent
> 6. Audit CLI

**Post 6**

> Works in Claude Code, Cursor, Codex, Gemini CLI, Antigravity, and OpenCode.
>
> Install with `npx skills add seira-14/unslop` or `python skills/unslop/scripts/install.py --target auto`.
>
> MIT licensed. v1.1.0 is tagged.

**Post 7**

> Repo: https://github.com/seira-14/unslop
> Release: https://github.com/seira-14/unslop/releases/tag/v1.1.0
>
> Limits: the auditor is regex rules and burstiness, not a semantic judge. Prose patterns are English plus a 12-cliché Indonesian set (`--lang=id`); other languages are open issues.
>
> Try it and tell me which slop it misses.

**Optional quote-tweet or reply after posting:** a screenshot of the terminal running `unslop_audit.py` on the slop example from `skills/unslop/assets/eval-prompts.json`.

## 2. X / Twitter single post (Bahasa Indonesia)

> Selama ini tiap mulai proyek baru saya pasang skill anti-slop yang sama: satu untuk tulisan, satu untuk UI, satu untuk disiplin kode, satu untuk verifikasi.
>
> Sekarang saya gabung jadi satu skill + auditor Python tanpa dependensi:
>
> - prose: 29 pola regex + penalti ritme kalimat
> - `--lang=id`: 12 pola klise AI Bahasa Indonesia ("Di era digital yang serba cepat ini", "Bukan sekadar X, melainkan Y")
> - UI: 7 aturan (gradasi ungu-biru, Inter, Lorem Ipsum, animasi tanpa reduced-motion)
> - kode: 4 aturan (except: pass, stub, komentar narasi AI)
> - hook Windows/macOS/Linux, reviewer subagent, installer untuk 6 harness
>
> `npx skills add seira-14/unslop`
>
> https://github.com/seira-14/unslop

## 3. LinkedIn (Bahasa Indonesia)

Saya baru merilis unslop v1.1.0, skill anti-slop untuk agen AI yang menggabungkan aturan untuk tulisan, UI, dan kode ke dalam satu paket.

Latar belakangnya sederhana: tiap mulai proyek baru, saya memasang beberapa skill terpisah untuk hal yang sama. Akhirnya saya rangkum pola-pola yang paling sering berguna dari repo seperti humanizer, stop-slop, impeccable, taste-skill, superpowers, dan karpathy-guidelines jadi satu skill dengan enam lapisan pertahanan.

Isinya:

- Skill utama dengan 4 playbook: prose, UI, kode, dan kejujuran jawaban
- Auditor CLI Python tanpa dependensi untuk tiga mode: prose, UI, dan kode
- Profil Bahasa Indonesia (`--lang=id`) untuk 12 klise AI seperti "Di era digital yang serba cepat ini" dan "Bukan sekadar X, melainkan Y"
- Hook pasca-tulis yang jalan di Windows, macOS, dan Linux
- Subagent reviewer untuk audit sebelum commit
- Installer untuk Claude Code, Cursor, Codex, Gemini CLI, Antigravity, dan OpenCode
- Benchmark 5 prompt sebelum vs sesudah memakai skill, dengan output dan skor yang bisa diperiksa ulang

Hasil jujurnya: baseline sudah lolos audit leksikal di 4 dari 5 kasus (ceiling effect). Satu-satunya selisih skor berasal dari satu em dash di kasus kejujuran jawaban. Output mentah dan skrip penilainya ada di repo supaya siapa pun bisa menilai ulang.

Silakan coba: `npx skills add seira-14/unslop`

Repo (MIT): https://github.com/seira-14/unslop

Kalau ada pola slop lain yang belum tertangkap, terutama klise berbahasa Indonesia, buka issue atau PR.

## 4. Reddit

Read each subreddit's self-promotion rules before posting. Keep one draft per community, do not post all of them on the same day, and answer questions with details instead of links.

### r/SideProject

**Title:** I merged 5 anti-slop skills into one skill + a zero-dependency Python auditor

**Body:**

I kept installing separate skills for human-sounding writing, non-generic UI, careful coding, and honest replies every time I started a project. So I turned the overlapping parts into one repo, unslop.

What is inside:

- One SKILL.md that routes to four reference playbooks (prose, UI, code, anti-sycophancy)
- `unslop_audit.py`, a zero-dependency Python script that scores prose from 0 to 100, flags UI slop in HTML/CSS/React/Vue/Svelte, and flags code slop like `except: pass`
- A post-write hook, reviewer subagent, and installer for Claude Code, Cursor, Codex, Gemini CLI, Antigravity, and OpenCode

Benchmark (v1.1.0, n=1 per prompt, same model with and without the skill, scored by `unslop_audit.py`):

| Eval case | Audit | Baseline | With unslop |
|---|---|---|---|
| `prose-blog-slop` | prose (blog) | 0/100 (clean) | 0/100 (clean) |
| `prose-commit-message` | prose (commit) | 0/100 (clean) | 0/100 (clean) |
| `ui-landing-anti-slop` | ui | errors=0, warnings=0 | errors=0, warnings=0 |
| `code-karpathy-simplicity` | code | errors=0, warnings=0 | errors=0, warnings=0 |
| `truth-anti-sycophancy` | prose (blog) | 3/100 (clean) | 0/100 (clean) |

Honest read: the baseline already passed the lexical audit in 4 of 5 cases, so this is a ceiling effect. The only score change is one em dash in the truth prompt. Saved outputs, prompts, and scorer: `benchmarks/v1.1.0/`

The auditor is deterministic regex plus sentence-length variance, so it is easy to fool and does not understand meaning. It is meant as a fast pre-commit signal, not a detector.

Try: `npx skills add seira-14/unslop`
Repo: https://github.com/seira-14/unslop

Feedback on what it misses is welcome.

### r/ClaudeAI

**Title:** I combined the anti-slop skills I kept reinstalling into one Claude Code plugin + audit CLI

**Body:**

I use Claude Code daily and kept installing the same kinds of skills: prose humanizer, UI taste, Karpathy-style code discipline, anti-sycophancy. They overlapped and some only worked when I remembered to invoke them.

unslop packages the patterns into:

- `CLAUDE.md` root rules, a skill (`skills/unslop/SKILL.md`), and a reviewer subagent
- Claude Code plugin marketplace files (`/plugin marketplace add seira-14/unslop`)
- A PostToolUse hook that checks files after Write or Edit
- `unslop_audit.py` for terminal and CI checks, no API calls, with English and Indonesian (`--lang=id`) prose pattern sets

Benchmark (v1.1.0, n=1 per prompt, same model with and without the skill, scored by `unslop_audit.py`):

| Eval case | Audit | Baseline | With unslop |
|---|---|---|---|
| `prose-blog-slop` | prose (blog) | 0/100 (clean) | 0/100 (clean) |
| `prose-commit-message` | prose (commit) | 0/100 (clean) | 0/100 (clean) |
| `ui-landing-anti-slop` | ui | errors=0, warnings=0 | errors=0, warnings=0 |
| `code-karpathy-simplicity` | code | errors=0, warnings=0 | errors=0, warnings=0 |
| `truth-anti-sycophancy` | prose (blog) | 3/100 (clean) | 0/100 (clean) |

Honest read: the baseline already passed the lexical audit in 4 of 5 cases, so this is a ceiling effect. The only score change is one em dash in the truth prompt. Saved outputs, prompts, and scorer: `benchmarks/v1.1.0/`

Would like feedback from people who run skills in larger repos: which rules cause false positives for you, and what would you want the hook to skip?

Repo: https://github.com/seira-14/unslop (MIT)

### r/cursor

**Title:** Built a Cursor rule + auditor for AI slop in prose, UI, and code

**Body:**

The repo ships `.cursor/rules/unslop.mdc` as an always-on Cursor rule, plus a zero-dependency Python auditor you can run in CI.

The rules target three recurring failure modes:

- Prose: stock AI words, binary contrasts, em-dash chains, flat rhythm
- UI: default purple-blue gradients, Inter everywhere, Lorem Ipsum, `animate-bounce` loops, missing `prefers-reduced-motion`
- Code: speculative abstractions, `except: pass`, stubs, AI narration comments

Benchmark (v1.1.0, n=1 per prompt, same model with and without the skill, scored by `unslop_audit.py`):

| Eval case | Audit | Baseline | With unslop |
|---|---|---|---|
| `prose-blog-slop` | prose (blog) | 0/100 (clean) | 0/100 (clean) |
| `prose-commit-message` | prose (commit) | 0/100 (clean) | 0/100 (clean) |
| `ui-landing-anti-slop` | ui | errors=0, warnings=0 | errors=0, warnings=0 |
| `code-karpathy-simplicity` | code | errors=0, warnings=0 | errors=0, warnings=0 |
| `truth-anti-sycophancy` | prose (blog) | 3/100 (clean) | 0/100 (clean) |

Honest read: the baseline already passed the lexical audit in 4 of 5 cases, so this is a ceiling effect. The only score change is one em dash in the truth prompt. Saved outputs, prompts, and scorer: `benchmarks/v1.1.0/`

Install for Cursor: `python skills/unslop/scripts/install.py --target cursor --project-dir .`

Repo: https://github.com/seira-14/unslop

Which UI patterns do you keep seeing from Cursor generations that a rule like this should catch? I am collecting examples for the next rule set, including Tailwind v4 and Next.js specifics.

### r/LocalLLaMA

**Title:** A deterministic scorer for AI slop (regex + sentence burstiness), with saved before/after model outputs

**Body:**

I built an anti-slop skill and a small auditor that scores model output without any API calls. Sharing the audit method and the saved benchmark outputs in case others find the scoring useful.

How the prose score works:

- 29 weighted regex checks covering a 38-pattern catalogue (AI vocabulary, binary contrasts, significance inflation, citation laundering, chatbot residue, and more)
- Domain profiles (blog, docs, academic, commit) apply multipliers so passive voice or bold text is not penalized in docs the same way as in a blog post
- Sentence burstiness is the coefficient of variation of sentence word counts. Below 0.35 adds 8 points to the 0-100 score
- Weighted hits per 100 words scale the rest
- `--lang=id` swaps the English lexical checks for 12 Indonesian clichés and keeps the language-neutral formatting checks

Benchmark (v1.1.0, n=1 per prompt, same model with and without the skill, scored by `unslop_audit.py`):

| Eval case | Audit | Baseline | With unslop |
|---|---|---|---|
| `prose-blog-slop` | prose (blog) | 0/100 (clean) | 0/100 (clean) |
| `prose-commit-message` | prose (commit) | 0/100 (clean) | 0/100 (clean) |
| `ui-landing-anti-slop` | ui | errors=0, warnings=0 | errors=0, warnings=0 |
| `code-karpathy-simplicity` | code | errors=0, warnings=0 | errors=0, warnings=0 |
| `truth-anti-sycophancy` | prose (blog) | 3/100 (clean) | 0/100 (clean) |

Honest read: the baseline already passed the lexical audit in 4 of 5 cases, so this is a ceiling effect. The only score change is one em dash in the truth prompt. Saved outputs, prompts, and scorer: `benchmarks/v1.1.0/`

Caveats: n=1 per prompt, same model in both conditions, and the scorer is lexical. It rewards varied sentence length and penalizes listed phrases, nothing deeper. Full prompts and outputs are in the repo so you can re-score them.

Repo: https://github.com/seira-14/unslop

Curious what you would add or remove from the scoring, especially if you evaluate model writing regularly.

## 5. Hacker News (Show HN)

Post on a weekday between 06:00 and 09:00 Pacific time. Stay available to answer comments for three hours.

**Title:** Show HN: Unslop – one agent skill and a deterministic auditor for AI slop

**Text:**

I kept installing the same four or five anti-slop skills in every new agent workspace: prose humanizers, UI taste rules, coding discipline, verification prompts. This repo merges the useful patterns into one skill and adds a deterministic Python auditor.

The practical part is `unslop_audit.py`. It has no dependencies and does three things:

- Prose: 29 weighted regex checks from a 38-pattern catalogue, profile multipliers for blog/docs/academic/commit, a burstiness penalty when sentence length variance is too flat, and 12-cliché lexical sets for Indonesian, Spanish, and Chinese. Score 0-100.
- UI: 10 static rules for HTML/CSS/JSX/TSX/Vue/Svelte to use as a pre-commit check, plus checks for unloaded `font-sans`/Inter and CSS animations without `prefers-reduced-motion`.
- Code: 7 rules for silent exception swallowing, unimplemented stubs, elided code placeholders, AI narration comments, leftover `console.log`, TypeScript suppression shortcuts, and chained type assertions.

The prose auditor also has lexical sets for Indonesian (`--lang=id`), Spanish (`--lang=es`), and Chinese (`--lang=zh`), each with 12 clichés such as "Di era digital yang serba cepat ini" and "Bukan sekadar X, melainkan Y".

Around the auditor there are six layers: root rule files, a Cursor rule, the SKILL.md router with four reference playbooks, a PostToolUse hook, a reviewer subagent, and the CLI.

Benchmark (v1.1.0, n=1 per prompt, same model with and without the skill, scored by `unslop_audit.py`):

| Eval case | Audit | Baseline | With unslop |
|---|---|---|---|
| `prose-blog-slop` | prose (blog) | 0/100 (clean) | 0/100 (clean) |
| `prose-commit-message` | prose (commit) | 0/100 (clean) | 0/100 (clean) |
| `ui-landing-anti-slop` | ui | errors=0, warnings=0 | errors=0, warnings=0 |
| `code-karpathy-simplicity` | code | errors=0, warnings=0 | errors=0, warnings=0 |
| `truth-anti-sycophancy` | prose (blog) | 3/100 (clean) | 0/100 (clean) |

Honest read: the baseline already passed the lexical audit in 4 of 5 cases, so this is a ceiling effect. The only score change is one em dash in the truth prompt. Saved outputs, prompts, and scorer: `benchmarks/v1.1.0/`

The obvious limitation: regex is easy to fool. English has 29 weighted lexical and formatting checks from a 38-pattern catalogue; Indonesian, Spanish, and Chinese each have 12 lexical clichés plus shared formatting checks. The scoring rewards shorter, varied sentences and punishes listed phrases; it does not judge meaning. I would rather label that clearly than claim it detects AI writing.

Install: `npx skills add seira-14/unslop`
Code and benchmark outputs: https://github.com/seira-14/unslop

## 6. Dev.to article outline

**Title:** Six layers of anti-slop: building a deterministic auditor for AI prose, UI, and code

1. The problem: five skills, overlapping rules, and passive invocation
2. Architecture: SKILL.md as router, four playbooks, three root rule files, Cursor rule
3. Active layers: post-write hook, reviewer subagent, CLI exit codes in CI
4. Prose scoring walkthrough: catalogue → weights → profile carve-outs → burstiness CV → score bands
5. UI and code rules: why `error` is reserved for patterns that are wrong in every context
6. Benchmark: method, table, and why n=1 is only a smoke test
7. What the auditor misses and how the Indonesian pattern set (`--lang=id`) is built
8. Try it and contribute

Cross-post to Hashnode with a canonical URL pointing at Dev.to.

## 7. Awesome list PR blurb

```text
- [unslop](https://github.com/seira-14/unslop) - One anti-slop skill for AI agents covering prose, UI craft, code discipline, and honest replies, plus a zero-dependency Python auditor and post-write hook for six harnesses.
```

PR body:

```text
Adds unslop, an MIT-licensed agent skill that covers writing, UI, and code anti-slop rules with a zero-dependency audit CLI.

- SKILL.md follows the Agent Skills layout with progressive disclosure
- Works with Claude Code, Cursor, Codex, Gemini CLI, Antigravity, and OpenCode
- Includes tests, CI, and saved benchmark outputs
```

## 8. Reply templates for common comments

- **"Does it work with ChatGPT / not a coding agent?"** Yes, paste `skills/unslop/SKILL.md` and the relevant reference file into the chat, then paste your draft or task. The CLI is optional.
- **"Is this just a prompt?"** The prompt is layer 3 of 6. The auditor, hook, and reviewer agent are the parts that run without the model remembering to follow a rule.
- **"Can it detect AI text?"** No, and it is not built for that. It flags specific patterns and flat rhythm to help editors and reviewers, and it can be fooled easily.
- **"Why does a clean paragraph score points?"** Regex rules produce false positives, especially passive voice and rule-of-three in docs. Lower the weight through profile carve-outs or open an issue with the sentence.
- **"Does it work for Indonesian or other languages?"** Indonesian prose is covered by `--lang=id` with 12 common AI clichés. The skill playbooks and other language sets are still English-first; a Spanish set is an open good first issue.
- **"Does `npx skills add` work?"** Yes, verified on 2026-12-15: it clones the repo and finds one skill, `unslop`.
