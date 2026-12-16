# Competitive landscape snapshot

Checked on 2026-12-16 through the GitHub REST API. Stars and push dates move daily; this file records what the API returned that day and what each project ships.

## Snapshot

| Repository | Stars | Last push | Release | CI | Tests | Changelog | Topics | Focus |
|---|---:|---|---|---|---|---|---:|---|
| heydamir/unslop | 30,671 | 2026-12-11 | none | no | yes | no | 0 | UI |
| erkamyaman/unslop-anything | 3,971 | 2026-12-14 | v4.0.0 | yes | yes | no | 20 | UI, mobile and web |
| theclaymethod/unslop | 1,361 | 2026-11-14 | none | yes | no | no | 0 | Prose, voice |
| felipebasurto/unslop-ui | 1,217 | 2026-11-25 | v1.0.2 | yes | no | yes | 8 | UI copy and surface |
| MohamedAbdallah-14/unslop | 213 | 2026-12-14 | unslop-v0.7.0 | yes | yes | yes | 20 | Prose |
| Logiaweb/limora-unslop | 143 | 2026-11-26 | none | no | no | yes | 0 | UI, icons |
| asavvin-pixel/unslop | 97 | 2026-07-14 | 1.1 | no | no | no | 6 | Prose |
| misbahsy/anti-ai-slop | 110 | 2026-09-14 | none | no | yes | no | 0 | Prose |
| jalaalrd/anti-ai-slop-writing | 666 | 2026-04-18 | none | no | no | no | 6 | Prose |
| mshumer/unslop | 577 | 2026-03-18 | none | no | no | no | 0 | CLI rewrite tool |
| blader/humanizer | 81,290 | 2026-12-13 | v5.0.0 | yes | yes | yes | 13 | Prose |
| seira-14/unslop (this repo) | 1 | 2026-12-16 | v1.1.0 | yes | yes | yes | 10 | Unified: prose, UI, code, truth |

The API does not expose install counts, so stars are only a rough signal of reach. Project age matters too: this repo was created on 2026-12-15, while blader/humanizer dates from 2026-01-18 and heydamir/unslop from 2026-10-29.

## What the leaders ship that this repo also has

- A short install command near the top of the README (`npx skills add ...`).
- A clear before-and-after block on the first screen.
- An honest limits section and a working local check command.
- A `skills.sh` badge and listing.
- A permissive license, README headings that scan well, and recent commits.

## Gaps closed in this update

- Added the skills.sh badge to both READMEs.
- Added a comparison table, a scope-limits section, and an FAQ to both READMEs.
- Added a Python version matrix (3.9, 3.11, 3.13) and a weekly scheduled CI run.
- Added a working contributing section with a local self-audit command.

## Remaining gaps against specialists

- No terminal demo GIF yet. Tracked as a good first issue.
- No dedicated voice-training command. `unslop` keeps a lighter match-your-voice prompt.
- One benchmark run with n=1 per prompt on a single model. A second model family is an open task.
- No package on npm or PyPI. Distribution relies on `npx skills add`, the installer script, and the Claude Code plugin marketplace.

## Directory and submission eligibility

| Target | Rule seen on 2026-12-16 | Current status | Action |
|---|---|---|---|
| skills.sh | Auto-indexes skills from GitHub | Listed; badge reports 1 skill | Badge added to README |
| AgentSkillsHub | Free queue needs a README, a license, and 10 stars or active commits | Submitted; not listed yet | Wait for review |
| hashgraph-online/awesome-ai-plugins | Catalog scan at 75+ points, then maintainer review | PR #1937 open, scan passed at 82 | Replied with hardening commit |
| HarnessMD/awesome-agent-capabilities | Repo validation script and maintainer review | PR #52 open, local validate passed | Wait |
| biTQ-m/awesome-antigravity-plugins | Validator parity across README and README_CN | PR #123 open, validator passed | Wait |
| VoltAgent/awesome-agent-skills | Requires real community usage; new skills are rejected | Not eligible on day 1 | Apply after adoption grows |
| travisvn/awesome-claude-skills | Needs social proof; bot closes PRs under 10 stars | Not eligible | Apply at 10+ stars |
| hesreallyhim/awesome-claude-code | Needs 14 days of age plus active commits, or 100 stars; issue form only | Not eligible | Apply after 2026-12-29 |
| ComposioHQ/awesome-claude-skills | Requires adding a skill folder to that repo and alphabetical README entry | Last push 2026-09-18 | Review later if the list is active again |

No submission was made to directories whose rules the repo does not meet yet.
