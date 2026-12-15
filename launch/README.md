# Launch kit

Everything needed to announce unslop v1.1.0 and work toward 100 GitHub stars in 30 days.

| File | Use |
|---|---|
| [social-posts.md](social-posts.md) | Ready-to-post copy for X, LinkedIn, Reddit, Hacker News, Dev.to, and awesome list PRs |
| [30-day-plan.md](30-day-plan.md) | Week-by-week distribution schedule, targets, and metrics to watch |
| [release-notes-v1.1.0.md](release-notes-v1.1.0.md) | Body text for the GitHub release (already published as `v1.1.0`) |

## Assets

- `assets/social-preview.png` (1280x640): use as the first image on X and LinkedIn, and as the GitHub social preview.
- `assets/unslop-banner.svg`: README banner.
- `benchmarks/v1.1.0/`: saved baseline and unslop outputs behind every number quoted in the posts.

## Before posting

1. Run `python benchmarks/score_outputs.py` and confirm the scores match the posts.
2. Run `python -m unittest discover -s tests -v` and confirm 15 tests pass.
3. Open the repo in a logged-out browser and read the first screen. The install command, banner, and benchmark table should be visible without scrolling on a laptop.
