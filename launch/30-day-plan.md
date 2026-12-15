# 30-day plan toward 100 GitHub stars

This plan assumes you post from your own accounts and reply to every comment for the first 48 hours after each post. No plan can guarantee a star count; the numbers below are targets and checkpoints, not promises.

## The math behind 100 stars

A typical conversion rate for a well-received developer tool post is 2-5 repo views per 100 visitors who see the link. Reaching 100 stars in a month needs roughly 2,500-4,000 repo views from the right audience, or one post that lands on the Hacker News front page or gets shared by a large account. Spread across four weeks, that is about 650-1,000 views per week.

| Week | Main goal | Ship | Distribute | Checkpoint |
|---|---|---|---|---|
| 1 | First launch | v1.1.0 tag and release, benchmark table, CONTRIBUTING, CI badge, issue templates | X thread, LinkedIn (Indonesian), Reddit r/SideProject, Show HN | 20-30 stars |
| 2 | Discoverability | Fix the first 3 bug reports, add 3 good first issues, submit to one awesome list | Awesome list PRs, reply to HN/Reddit threads, Indonesian dev communities | 40-50 stars |
| 3 | Depth and proof | v1.2.0 from the community backlog (Tailwind v4 UI rules or SARIF export), second benchmark run with another model, 20-second terminal GIF | Dev.to technical article, Indonesian X/LinkedIn post leading with `--lang=id`, r/ClaudeAI and r/cursor | 65-75 stars |
| 4 | Second wave | Next release from community PRs, README polish from feedback | r/LocalLLaMA technical post, Show HN follow-up or relevant weekly threads, update X thread | 90-100+ stars |

## Week 1: launch (days 1-7)

Day 1
- Publish the `v1.1.0` release with the notes in `launch/release-notes-v1.1.0.md`.
- Post the X thread from `launch/social-posts.md` with `assets/social-preview.png` attached to the first post.
- Post the Indonesian version on LinkedIn between 08:00 and 10:00 WIB.
- Submit Show HN between 06:00 and 09:00 Pacific time on a weekday. Stay online for three hours to answer comments.

Day 2
- Post on r/SideProject, then r/ClaudeAI the next day. Each subreddit gets its own draft; read its self-promotion rules first.
- Reply to every comment. Turn bug reports into issues the same day.

Day 3-7
- Post in Indonesian developer communities (Telegram or Discord groups, LinkedIn comments) with the Indonesian draft.
- Turn any missing pattern or unclear install step into a labeled issue.
- Check GitHub Insights, Traffic daily and note where views come from.

## Week 2: discoverability (days 8-14)

- Open PRs to these awesome lists. Read each contribution guide first and add the entry in the existing format:
  - `VoltAgent/awesome-agent-skills`
  - `ComposioHQ/awesome-claude-skills`
  - `travisvn/awesome-claude-skills`
- Run `npx skills add seira-14/unslop` in a clean directory and confirm the skill appears on skills.sh. Fix any install warnings the same day.
- Add three to five `good first issue` labels: Spanish prose profile, Tailwind v4 UI rules, SARIF export, terminal GIF, benchmark runs with other models.
- Ask two developer friends for an honest review of the README first screen. Fix whatever confused them.

## Week 3: depth and proof (days 15-21)

- The Indonesian pattern set (`--lang=id`) already ships in v1.1.0. Lead the Indonesian posts with it: it is a concrete difference from English-only anti-slop repos. Run `python skills/unslop/scripts/unslop_audit.py --lang=id --profile=blog artikel.md` on a real draft before posting the result.
- Ship v1.2.0 from the community backlog: pick the most requested issue (Tailwind v4 UI rules, SARIF export, or a second language set) and credit the contributor in the release notes.
- Publish a technical article on Dev.to (outline in `launch/social-posts.md`) and cross-post to Hashnode with a canonical link.
- Record a 20-second terminal GIF: run `unslop_audit.py` on a slop file, show the failing `--strict` exit, rewrite, run again and pass. Put it near the top of the README.
- Post the story angle on r/ClaudeAI and r/cursor.

## Week 4: second wave (days 22-30)

- Post the technical breakdown on r/LocalLLaMA: how deterministic scoring works, what it misses, and the benchmark numbers. Do not disguise it as a question; state that you built it.
- Post an Indonesian LinkedIn follow-up with the v1.2.0 feature (or the `--lang=id` flag if v1.2.0 slips) and one concrete before and after example.
- Merge or respond to every community PR. Release v1.2.1 with contributor credit.
- Post a short progress update on X ("30 days, X stars, what I learned about launching a dev tool") and link the repo once.

## Metrics to track weekly

| Metric | Where to find it | What to do if it stalls |
|---|---|---|
| Repo views and unique visitors | Insights > Traffic | Change the first screen of the README, not the whole repo |
| Referring sites | Insights > Traffic > Referrers | Double down on the source that sends the most views |
| Clones | Insights > Traffic | If clones are high and stars are low, the README lacks a visible reason to star |
| Stars per 100 views | Stars divided by unique visitors | Below 2 means the value proposition is unclear |
| Open issues answered within 24h | GitHub notifications | Reply faster; contributors rarely return after a silent week |

## Things not to do

- Do not buy stars, join star-exchange groups, or use bots. It risks the account and the repo.
- Do not paste identical promotional text into several subreddits on the same day.
- Do not claim benchmark numbers that the saved outputs in `benchmarks/` do not reproduce.
- Do not promise "detects AI text" or evasion. The README states the tool improves clarity and reviewer signal, not detector scores.
