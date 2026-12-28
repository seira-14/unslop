# Target: 100 GitHub stars in 30 days

Goal: take `seira-14/unslop` from 1 star to 100 stars by 2027-01-15, using legitimate distribution only. This is the live tracker. The pre-launch schedule in [30-day-plan.md](30-day-plan.md) stays as reference; this file records what actually happened and what to do next.

No plan guarantees a star count. The numbers below are checkpoints for decisions, not promises.

## Baseline (measured 2026-12-17, Day 2)

| Metric | Value | Source |
|---|---|---|
| Stars | 1 | GitHub API |
| Forks | 0 | GitHub API |
| Watchers | 0 | GitHub API |
| Open issues | 5 good-first issues (#3 to #7) | GitHub API |
| Unique visitors, last 14 days | 3 (14 views) | Insights > Traffic |
| Clones, last 14 days | 85 unique (220 total) | Insights > Traffic |
| Top referrer | github.com (5 views) | Insights > Traffic |

What is already live:

- `v1.1.0` release, CI on Python 3.9, 3.11, and 3.13 (green on `348dc83`), and the skills.sh listing.
- `v1.2.0` release published 2026-12-24 with SARIF export, Spanish and Chinese profiles, and the new UI and code rules (tag `v1.2.0`, commit `0008e0b`).
- Dark hero banner at the top of both READMEs, `unslop-prompt.md` paste-ready prompt, comparison and FAQ sections.
- X thread posted 2026-12-16 and one reply under the viral @BenjaminUIX "10 skills that kill AI slop" post (974.1K views; 1 view on our reply at last check).
- Directory listings: merged into awesome-ai-plugins (#1937, HOL AI Plugin Registry) on 2026-12-16 and awesome-antigravity-plugins (#123) on 2026-12-17. awesome-agent-capabilities #52 is still open. AgentSkillsHub is queued.
- Weekly repo check automation every Monday 09:00 WIB (next: 2026-12-21).

What is blocked or unstarted:

| Channel | State on 2026-12-17 | Unblock action |
|---|---|---|
| Reddit (r/SideProject, r/ClaudeAI, r/cursor, r/LocalLLaMA) | Logged out in browser; copy ready in [social-posts.md](social-posts.md) | Log in, read each subreddit's self-promotion rules, post one subreddit per day |
| Hacker News Show HN | New account restricted at `/showlim` | Build real comment history for two weeks, retry in week 4 |
| Dev.to / Hashnode | Logged out; article is outlined only | Log in, write the full article, cross-post with canonical link |
| LinkedIn (Indonesian) | Logged out | Log in, post the Indonesian draft from [social-posts.md](social-posts.md) |

## Conversion math

These are planning assumptions, not measured rates. Check them against real traffic every Monday and replace them with your own numbers.

- Assumption: 2 to 5 unique repo visitors out of every 100 leave a star. A useful README for this kind of tool should convert in that range. Our current sample is 1 star from 3 unique visitors, which is too small to conclude anything.
- At 2% conversion, 100 stars needs about 5,000 unique visitors. At 5%, about 2,000.
- With 3 unique visitors today and 29 days left, reaching 100 stars requires roughly 70 to 170 new unique visitors per day.
- Current traffic is about 0.2 unique visitors per day. The gap is reach, not repo polish. Every remaining action should either put the repo in front of more relevant developers or improve the share of visitors who click Star.

Track this ratio weekly: stars gained divided by new unique visitors. Below 1% means the first screen of the README is not selling the repo. High views with low clicks means the pitch is off. Low views means distribution is the problem.

## Weekly checkpoints

| Window | Dates | Target cumulative stars | Expected range | Main outcome | Review decision |
|---|---|---|---|---|---|
| Week 1 | Dec 16 to 22 | 10 | 5 to 15 | Reddit post live on r/SideProject, Dev.to article published, two Indonesian community posts, first directory PR accepted | Below 5: stop new channels, rewrite the first README screen, ask 5 target users directly |
| Week 2 | Dec 23 to 29 | 25 | 12 to 35 | Cut v1.2.0 from the Unreleased audit upgrades (SARIF export, Spanish and Chinese profiles, Tailwind v4 UI rules), 20-second terminal GIF in README, r/ClaudeAI and r/cursor posts | Below 12: double down only on the top referrer, drop the rest |
| Week 3 | Dec 30 to Jan 5 | 50 | 25 to 60 | Technical article on Dev.to and Hashnode, r/LocalLLaMA breakdown, Indonesian post leading with `--lang=id`, first external PR answered | Below 25: revise the target for this cycle or extend the deadline, never the rules |
| Week 4 | Jan 6 to 12 | 80 | 45 to 90 | v1.2.1 with contributor credit, Show HN retry if the account restriction lifted, progress update post on X with GIF, gated directories revisited (`hesreallyhim` needs 14 days of age and active commits, met by Dec 30) | Below 45: commit to a 60-day continuation with the best two channels only |
| Close | Jan 13 to 15 | 100 | 60 or more | Final retro: log referrers, conversion rate, best post, and next 30-day target | Write the retro in this file |

Directory gates to revisit as stars grow: AgentSkillsHub and `travisvn` at 10 stars, `heilcheng` at 20 stars and 14 days, `awesome-opencode` at 25 stars and 30 days, `VoltAgent` after visible community usage, `hesreallyhim` at 14 days plus active commits or 100 stars.

## Next 7 days (Dec 17 to 22)

- [ ] Log in to Reddit, read r/SideProject rules, post the prepared draft. Disclose that you built it. Reply to every comment within the first hour.
- [ ] Log in to Dev.to and publish the full article. Outline is in [social-posts.md](social-posts.md). Add one real before/after scored with `unslop_audit.py`.
- [ ] Post one Indonesian LinkedIn update and one Indonesian community post (Telegram or Discord). Lead with `--lang=id` and the paste-ready `unslop-prompt.md`.
- [ ] Reply to the two open X threads where a relevant answer adds value. Do not drop the link unless asked.
- [ ] Check awesome-agent-capabilities #52 and reply to any maintainer comments the same day. The other two directory PRs are merged.
- [ ] Run the weekly review on Dec 21: stars, views, uniques, clones, referrers, conversion rate. Update the weekly log below.
- [ ] Pick the v1.2.0 issue to ship in week 2 and comment on it with a plan.

Posting cadence cap: two self-referential posts per day across all channels, one subreddit per day, no identical text across platforms. Replies to other people's posts should be useful even with the link removed.

## Channel board

| Channel | Status | Next action | Constraint |
|---|---|---|---|
| X `@alifahgs` | Thread and one reply live | Two useful replies per day on relevant anti-slop and AI-coding posts; weekly progress post | No engagement pods, no mass link replies |
| Reddit | Blocked on login | r/SideProject first, then r/ClaudeAI, r/cursor, r/LocalLLaMA on separate days | Follow each subreddit's self-promotion rules, disclose ownership |
| Hacker News | Show HN blocked for new accounts | One substantive comment per day; retry Show HN in week 4 | Do not bypass `/showlim` with disguised link posts |
| Dev.to + Hashnode | Blocked on login, outline only | Publish full article, cross-post with canonical URL | One account, honest benchmark n=1 note |
| LinkedIn | Blocked on login | Indonesian post from the draft | Do not reuse Reddit title and body verbatim |
| skills.sh | Listed | Keep badge and install command working | None |
| Directories | 2 listings merged, 1 PR open, 1 queued | Reply to the #52 maintainer, revisit gated lists at each star threshold | Respect each list's contribution guide and gates |
| Indonesian communities | Not started | Two posts in week 1, then one per week | Share as a builder asking for feedback, not as an ad |

## Weekly log

Fill this in every Monday during the weekly repo check and at close.

| Date | Stars | Delta | Unique visitors (14d) | Views (14d) | Top referrer | Stars per 100 uniques | Top action that week | Decision |
|---|---|---|---|---|---|---|---|---|
| 2026-12-17 (baseline) | 1 | 0 | 3 | 14 | github.com | not meaningful yet | X thread, X reply, directory PRs | Blocked on Reddit and Dev.to login |
| 2026-12-21 | 1 | 0 | 6 | 23 | github.com | 16.7 (n too small) | Quickdraw, profile completion, 2 directory listings merged, issue #10 opened | 1 < 5: pause new channels, rewrite the first README screen, ask 5 target users directly; promotion still blocked pending approval |
| 2026-12-28 | 1 | 0 | 30 | 69 | github.com | 3.3 (n too small) | v1.2.0 release (12-24), issue #11 and external PR #12, tagline and banner refresh, branch ruleset Protect main active | 1 < 12: double down only on the top referrer (github.com), drop the rest; promotion posts still awaiting explicit user approval; directory PR #52 has 0 comments |
| 2027-01-04 | | | | | | | | |
| 2027-01-11 | | | | | | | | |
| 2027-01-15 (close) | | | | | | | | |

## Daily log, week 1

Add one row per day. Keep it short.

| Date | Stars | Action taken | Result or blocker |
|---|---|---|---|
| 2026-12-17 | 1 | | |

## Guardrails

1. No bought stars, star-exchange groups, bots, engagement pods, or coordinated voting. They risk the account and the repo, and they falsify the only metric this plan tracks.
2. No fabricated benchmarks, screenshots, or user counts. The GitHub benchmark stays labeled n=1 smoke test with a ceiling effect.
3. Disclose ownership every time. "I built unslop" is part of the post or the first reply.
4. Respect each platform's rules. HN's new-account restriction stays respected until it lifts on its own.
5. If a target is missed, change the plan or extend the window. Do not change the numbers.

## Related files

- [30-day-plan.md](30-day-plan.md): original week-by-week schedule and metric definitions
- [social-posts.md](social-posts.md): ready-to-paste copy per platform
- [competitive-landscape.md](competitive-landscape.md): similar repos and directory eligibility
- [README.md](README.md): live submissions and blocked channels
- [daily-log.md](daily-log.md): one row per day from 2026-12-18 to 2027-01-13
- [competitive-watch.md](competitive-watch.md): daily rival scan log and feature scoreboard
- [account-growth.md](account-growth.md): 5-achievement plan, profile polish checklist, follower checkpoints
