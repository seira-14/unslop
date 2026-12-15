## What changed

One or two sentences describing the change and why it is needed.

Closes #

## Type

- [ ] New prose, UI, or code detector
- [ ] Bug fix
- [ ] Documentation or benchmark
- [ ] Installer, hook, or harness integration

## Verification

Paste the exact commands you ran and the observed result:

```text
python -m unittest discover -s tests -v

```

```text
python skills/unslop/scripts/unslop_audit.py --profile=docs --strict README.md README.id.md skills/unslop/SKILL.md

```

## Checklist

- [ ] Tests cover both a positive sample and a clean sample for any new detector
- [ ] Existing rules and thresholds are unchanged or the change is explained above
- [ ] Public prose follows the unslop style (plain verbs, no hype, exact facts)
- [ ] Commit messages name the concrete change
