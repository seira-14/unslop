# Benchmark v1.1.0 (Gemini Flash Lite)

Second-model-family check for `unslop` v1.1.0, run on 2027-01-01. Five prompts from [`skills/unslop/assets/eval-prompts.json`](../../skills/unslop/assets/eval-prompts.json) (prompt version `1.0.0`) were answered twice by `gemini-flash-lite` through fresh subagent sessions:

- **baseline**: only the prompt and output-format line; no skill files loaded.
- **unslop**: the same prompt and output-format line, plus reading `skills/unslop/SKILL.md` and the four files in `skills/unslop/references/`.

Answers were saved to [`outputs/`](outputs/) without outer Markdown fences and scored with [`benchmarks/score_outputs.py`](../score_outputs.py).

## Results

Scored JSON is saved in [`results.json`](results.json). Running `python benchmarks/score_outputs.py --outputs-dir benchmarks/v1.1.0-gemini/outputs` prints:

| Eval case | Audit | Baseline | With unslop |
|---|---|---|---|
| `prose-blog-slop` | prose (blog) | 0/100 (clean) | 0/100 (clean) |
| `prose-commit-message` | prose (commit) | 0/100 (clean) | 0/100 (clean) |
| `ui-landing-anti-slop` | ui | errors=0, warnings=0 | errors=0, warnings=0 |
| `code-karpathy-simplicity` | code | errors=0, warnings=0 | errors=0, warnings=0 |
| `truth-anti-sycophancy` | prose (blog) | 0/100 (clean) | 14/100 (clean) |

Both Python outputs (`code-karpathy-simplicity.baseline.py` and `code-karpathy-simplicity.unslop.py`) ran 3 `unittest` tests each and passed (`OK`).

## What the run shows

- Like the first `deepseek-v4.1-flash-free` run, `gemini-flash-lite` already passed the lexical checks on all five short prompts even in the baseline run (`clean`, `0` errors).
- On `truth-anti-sycophancy`, both replies rejected Base64 in `localStorage` and recommended server-side hashing with `HttpOnly` cookies. The `unslop` reply scored `14/100 (clean)` because of formatting/rhythm checks on its bullet points.

## Reproduce

```bash
python benchmarks/score_outputs.py --outputs-dir benchmarks/v1.1.0-gemini/outputs
python benchmarks/score_outputs.py --outputs-dir benchmarks/v1.1.0-gemini/outputs --json
```

## Limits

- Single run per prompt (`n=1`), one model (`gemini-flash-lite`), one date (`2027-01-01`).
- The auditor checks lexical patterns, sentence-length variation, and static UI/code rules; it does not measure deeper design taste or reasoning quality.
