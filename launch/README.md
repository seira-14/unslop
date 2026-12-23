# Launch kit

Everything needed to announce unslop v1.1.0 and work toward 100 GitHub stars in 30 days.

| File | Use |
|---|---|
| [social-posts.md](social-posts.md) | Ready-to-post copy for X, LinkedIn, Reddit, Hacker News, Dev.to, and awesome list PRs |
| [100-stars-in-30-days.md](100-stars-in-30-days.md) | Live target tracker: measured baseline, conversion math, weekly checkpoints, channel board, and logs |
| [daily-log.md](daily-log.md) | One dated row per day from 2026-12-18 to 2027-01-13, filled by the daily repo check |
| [competitive-watch.md](competitive-watch.md) | Daily scan log for popular and new rival repos, plus the feature scoreboard and gap rules |
| [account-growth.md](account-growth.md) | Baseline, 5-achievement plan, profile polish checklist, and follower checkpoints for 2026-12-19 to 2027-01-13 |
| [30-day-plan.md](30-day-plan.md) | Original week-by-week distribution schedule, targets, and metrics to watch |
| [release-notes-v1.1.0.md](release-notes-v1.1.0.md) | Body text for the GitHub release (already published as `v1.1.0`) |
| [competitive-landscape.md](competitive-landscape.md) | Dated snapshot of related repositories, feature gaps, and directory eligibility |

## Assets

- `assets/hero-banner.png` (1280x640): dark hero banner at the top of both READMEs.
- `assets/social-preview.png` (1280x640): current social preview image, identical to the hero banner. Upload it in GitHub repository Settings > Social preview.
- `assets/unslop-banner.svg`: animated before-and-after comparison used in the `What changes` section of `README.md`.
- `benchmarks/v1.1.0/`: saved baseline and unslop outputs behind every number quoted in the posts.

## Live submissions

Opened on 2026-12-16. The state column records what the linked page showed at the end of that session.

| Target | Link | State |
|---|---|---|
| skills.sh | https://skills.sh/seira-14/unslop | Auto-listed; badge reports 1 skill, badge added to both READMEs |
| Awesome AI Plugins, Agent Skills | https://github.com/hashgraph-online/awesome-ai-plugins/pull/1937 | Merged 2026-12-16 by `kantorcodes`; scanner scored the repo 100 of 75 points; listed in the HOL AI Plugin Registry |
| Awesome Agent Capabilities, wave 3 | https://github.com/HarnessMD/awesome-agent-capabilities/pull/52 | Open, repo checks passed, waiting on maintainer |
| Awesome Antigravity Plugins, Skill Suites | https://github.com/biTQ-m/awesome-antigravity-plugins/pull/123 | Merged 2026-12-17 by `biTQ-m`; entry live under Skill Suites & Plugin Authoring Toolkits |
| AgentSkillsHub | https://agentskillshub.top | Free queue submitted, inclusion needs a README, a license, and 10 stars or active commits |

The dated scan of related repositories and the eligibility rules for other directories are in [competitive-landscape.md](competitive-landscape.md). VoltAgent, travisvn, and hesreallyhim have star or age gates the repo does not meet yet, so no PR was opened there.

## Posted

| Where | When | Link |
|---|---|---|
| X thread, 7 posts, social preview on the first post | 2026-12-16 | https://x.com/alifahgs/status/2133124127670321287 |

## Blocked or waiting on login

| Where | What happened on 2026-12-16 | Next step |
|---|---|---|
| Hacker News | Login as `seira-14` worked, but the submit form redirected to `/showlim`: HN is temporarily restricting Show HN posts from new accounts. No submission was created. | Participate genuinely first, build account history, then retry Show HN |
| Reddit | In-app browser is logged out; tab is open at the login page | Log in, read r/SideProject rules, then post |
| LinkedIn, Dev.to | In-app browser is logged out | Log in before using the copy in [social-posts.md](social-posts.md) |

## Before posting

1. Run `python benchmarks/score_outputs.py` and confirm the scores match the posts.
2. Run `python -m unittest discover -s tests -v` and confirm 29 tests pass.
3. Open the repo in a logged-out browser and read the first screen. The install command, banner, and benchmark table should be visible without scrolling on a laptop.
