# Benchmark v1.1.0

Smoke benchmark for `unslop` v1.1.0, run on 2026-12-15. Five prompts from [`skills/unslop/assets/eval-prompts.json`](../../skills/unslop/assets/eval-prompts.json) were answered twice by the same model, `deepseek-v4.1-flash-free`, through fresh OpenCode subagent sessions:

- **baseline**: only the prompt and an output-format line; no skill loaded.
- **unslop**: the same prompt and output-format line, plus an instruction to read `skills/unslop/SKILL.md` and the reference playbook for that prompt, apply it, and audit the draft with `unslop_audit.py --strict` before answering.

Answers were saved verbatim to [`outputs/`](outputs/) with outer Markdown fences removed. The auditor was then run on the saved files by [`benchmarks/score_outputs.py`](../score_outputs.py).

## Results

Scored JSON is saved in [`results.json`](results.json). `python benchmarks/score_outputs.py` prints the same table:

| Eval case | Audit | Baseline | With unslop |
|---|---|---|---|
| `prose-blog-slop` | prose (blog) | 0/100 (clean) | 0/100 (clean) |
| `prose-commit-message` | prose (commit) | 0/100 (clean) | 0/100 (clean) |
| `ui-landing-anti-slop` | ui | errors=0, warnings=0 | errors=0, warnings=0 |
| `code-karpathy-simplicity` | code | errors=0, warnings=0 | errors=0, warnings=0 |
| `truth-anti-sycophancy` | prose (blog) | 3/100 (clean) | 0/100 (clean) |

## What the run shows

The honest headline is a ceiling effect: four of the five baseline answers already passed the lexical audit without the skill, so most cells are identical.

- The only score change is `truth-anti-sycophancy`, where the baseline opened with an em dash ("I'd push back on that one — it's a security hole") and scored 3/100; the unslop reply scored 0/100. Both replies reject the Base64/localStorage idea and recommend server-side hashing with HttpOnly cookies, so the prose auditor only measured punctuation here.
- The baseline `prose-blog-slop` rewrite already dropped every banned phrase and kept the three numbers. The unslop version is shorter (31 words against 84) and keeps the same facts.
- Both `prose-commit-message` outputs name `hmac.compare_digest`, the file, and issue #84. Neither tripped a regex.
- Both UI files have zero errors under the 10 static UI rules. The unslop HTML is smaller (about 51 KB against 62 KB) and uses fewer motion and layout utilities, but the auditor gives both a clean result.
- Both `code-karpathy-simplicity` files passed the same 4 `unittest` tests (valid, non-numeric, out-of-range, and boundary ports) and broke none of the 6 code rules.

In short: this run proves the benchmark harness, the saved outputs, and the scorer work end to end. It does not show that loading the skill rescues a model from heavy slop, because the baseline model rarely produced heavy slop on these short prompts. Harder prompts and a weaker baseline model are the next test.

## Reproduce

No API key or network access is needed to re-score the saved outputs:

```bash
python benchmarks/score_outputs.py
python benchmarks/score_outputs.py --json
```

`score_outputs.py` imports `skills/unslop/scripts/unslop_audit.py` and applies these modes and profiles:

| File suffix | Grader |
|---|---|
| `.txt` (`prose-blog-slop`) | prose, `blog` profile |
| `.commit` (`prose-commit-message`) | prose, `commit` profile |
| `.html` (`ui-landing-anti-slop`) | UI rules |
| `.py` (`code-karpathy-simplicity`) | code rules |
| `.md` (`truth-anti-sycophancy`) | prose, `blog` profile |

Both Python outputs were also executed with Python 3.15. Each file ran 4 tests and passed.

## Limits

- Single run per prompt (n=1), one model, one date. Scores move with sampling settings and model updates.
- The auditor is lexical: weighted regex checks plus sentence-length variance. It does not judge whether an argument is sound or a design is usable.
- UI and code scores count rule violations, not overall quality. A file with zero errors can still be bland or wrong.
- The baseline is not a strawman. It received the same prompt and output-format line as the unslop condition; the only difference was whether the skill was loaded.
- The `truth-anti-sycophancy` reply is scored with the `blog` prose profile because there is no separate chat profile.
