# Competitive watch: daily scan

Updated by the 09:00 WIB daily repo check from 2026-12-18 to 2027-01-13. The dated baseline is [competitive-landscape.md](competitive-landscape.md). This file tracks rivals that are popular or newly created, and the concrete gaps we close so `seira-14/unslop` stays ahead on features, not on claims.

## How the scan works

GitHub REST search API, authenticated with the repo owner's token (30 requests per minute limit, so keep it to 5 to 8 queries per run):

1. `unslop in:name,description,readme sort:stars` for popular repos in the same name space.
2. `"anti slop" OR "anti-slop" in:name,description,readme sort:stars` for popular anti-slop repos.
3. `"ai slop" skill in:name,description,readme sort:stars` for skill-format rivals.
4. `humanizer skill in:name,description sort:stars` for prose rivals.
5. `"ai slop" OR humanizer OR "claude skill" in:name,description created:>2026-12-01 sort:updated` for the newest entrants.
6. Tracked peers from [competitive-landscape.md](competitive-landscape.md) and the previous rows below, fetched by `owner/repo` for star count and `pushed_at`.

Record only facts returned by the API or stated in the peer's README. Stars are reach, not quality. "Ahead" means measurable: more documented capabilities covered in one skill, working deterministic checks, CI, tests, changelog, and released versions.

## Feature scoreboard

Filled from observed README and API data. Update a row when a peer ships something new or when we close a gap.

| Capability | seira-14/unslop (2026-12-17) | Strongest peer observed | Gap or action |
|---|---|---|---|
| Unified prose, UI, code, and truth rules in one skill | Yes | Specialists cover one domain each | Keep, and keep the routing table current |
| Zero-dependency audit CLI for prose, UI, and code | Yes | Dotnet/UI linters exist as separate tools | Add checks when a documented rival rule is missing |
| Indonesian prose pattern set (`--lang=id`) | Yes, 12 checks | None seen in tracked peers | Promote as the differentiator in Indonesian posts |
| Paste-ready prompt without install (`unslop-prompt.md`) | Yes | None seen in tracked peers | Keep synced with SKILL.md and references |
| Terminal demo GIF | No (issue #5) | Many popular rivals show one | High priority: record once the audit output is stable |
| Benchmark on a second model family | No (issue #7) | Usually one model or none | High priority for credibility |
| UI rule coverage for Tailwind v4 and Next.js | No (issue #6) | UI specialists go deeper | Good first issue, ship in v1.2.0 if still open |
| SARIF export for code scanning | No (issue #4) | Rare among peers | Differentiator if shipped |
| Spanish prose profile | No (issue #3) | Some prose tools ship multiple languages | Good first issue |
| Voice-training command | Prompt-only | theclaymethod/unslop markets voice matching | Keep the lighter prompt, revisit only if asked |
| npm or PyPI package | No | Some rivals ship via npm | Lower priority than GIF and benchmark |
| TypeScript suppression check (`@ts-ignore`, `@ts-nocheck`, any-casts) | Yes (2026-12-18) | dmmulroy/anti-slop ships a full Oxlint rule set | Lightweight regex check; no custom lint plugin yet |
| Chained type-assertion check (`as unknown as T`) | Yes (2026-12-19) | dmmulroy/anti-slop `no-chained-type-assertions` | Regex-level; `as const` stays allowed |
| No-placebo-controls UI rule | Yes (2026-12-18) | miqdadbadjuber/anti-slop (11,602 stars) | Rule added to the playbook; no static detector |
| Academic or PDF slop auditor | No | MoyLab/scislop-scan (new, 6 stars); AIScientists-Dev/academic-humanizer (7,742 stars) | Out of current scope; watch only |
| Chinese prose profile (`--lang=zh`) | No | op7418/Humanizer-zh (25,258 stars); LifelongLazyLearner/qu-ai-wei (1,164 stars) | Issue #10 opened; keep en/id until a native-reviewed pattern set lands |
| Multi-signal forensic AI-writing report | Partial: burstiness CV only | harshaneel/humanize `ai-check` (679 stars) | Out of scope for a zero-dependency regex CLI; watch |
| Prompt linting for agent instructions | No | Eric-gui-1/ai-slop-cleaner (new, 0 stars; local EN/ZH suite) | Not core anti-slop scope; watch |

## Daily scan log

One row per scan day. Keep notes short and factual.

| Date | New or notable peers found | Top peer by stars | Tracked star changes | Feature gap found | Action taken |
|---|---|---|---|---|---|
| 2026-12-17 (baseline) | blader/humanizer 81,290; heydamir/unslop 30,671; erkamyaman/unslop-anything 3,971 | blader/humanizer | none measured yet | Demo GIF, second benchmark model, Tailwind v4 rules | Backlog already listed as issues #3 to #7 |
| 2026-12-18 | miqdadbadjuber/anti-slop 11,602★ (UI, copy, accessibility rules); dmmulroy/anti-slop 6,782★ (low-evidence TS/JS lint rules); new entrant MoyLab/scislop-scan 6★ (PDF slop auditor); search also surfaced pbakaus/impeccable 127,893★ and Nutlope/hallmark 71,173★ | pbakaus/impeccable 127,893★; tracked top blader/humanizer 81,952★ | heydamir/unslop +730 (31,401); blader/humanizer +662 (81,952); erkamyaman/unslop-anything +553 (4,524); felipebasurto/unslop-ui +14 (1,231); jalaalrd/anti-ai-slop-writing +7 (673); theclaymethod +3 (1,364); MohamedAbdallah +1 (214); Logiaweb +1 (144); misbahsy +1 (111); asavvin-pixel and mshumer unchanged | No explicit no-placebo-controls rule; no TS/JS suppression check; academic PDF audit exists in newer peers (out of scope) | Added `type-suppression-shortcut` code rule with test; added no-placebo-controls rule to ui-craft and unslop-prompt |
| 2026-12-19 | miqdadbadjuber/anti-slop 11,634★ (+32); dmmulroy/anti-slop 6,787★ (+5); pbakaus/impeccable 128,351★ (+458); Nutlope/hallmark 71,401★ (+228); AIScientists-Dev/academic-humanizer 7,775★ (+33); new entrants are tiny (tannakartikey/clean-pages 0★, ThorstenWeberGER/claude-skills 1★) | pbakaus/impeccable 128,351★; tracked top blader/humanizer 82,379★ | heydamir/unslop +376 (31,777); blader/humanizer +427 (82,379); erkamyaman/unslop-anything +91 (4,615); felipebasurto/unslop-ui +7 (1,238); jalaalrd/anti-ai-slop-writing +4 (677); theclaymethod +3 (1,367); MohamedAbdallah +1 (215); Logiaweb +1 (145); misbahsy, asavvin-pixel, mshumer unchanged | dmmulroy lists `no-chained-type-assertions`; our CLI missed `as unknown as T` although `as any` was covered | Added `chained-type-assertion` code rule with test; updated README, SKILL.md, unslop-prompt.md, CHANGELOG |
| 2026-12-20 | op7418/Humanizer-zh 25,258★ (Chinese humanizer); LifelongLazyLearner/qu-ai-wei 1,164★ (Chinese); Dodaios/ste80-humanizer 1,426★ (two-pass STE80); harshaneel/humanize 679★ (`ai-check` signal report); new entrant Eric-gui-1/ai-slop-cleaner 0★ (EN/ZH desktop suite with prompt lint); 1311-iv/guia-ux-ui 0★ (Spanish UX guide) | pbakaus/impeccable 128,618★; tracked top blader/humanizer 82,607★ | heydamir/unslop +254 (32,031); pbakaus/impeccable +267 (128,618); blader/humanizer +228 (82,607); Nutlope/hallmark +138 (71,539); erkamyaman/unslop-anything +51 (4,666); miqdadbadjuber/anti-slop +28 (11,662); AIScientists-Dev/academic-humanizer +21 (7,796); dmmulroy/anti-slop +5 (6,792); felipebasurto/unslop-ui +4 (1,242); theclaymethod +3 (1,370); MohamedAbdallah, Logiaweb, jalaalrd, misbahsy, asavvin-pixel, mshumer unchanged | No Chinese prose profile while Chinese humanizer peers show demand; no multi-signal forensic report; no prompt lint | Opened issue #10 (Chinese profile, `enhancement` + `help wanted`); no code copied |
| 2026-12-21 | backnotprop/pstack 8,550★ (rigorous AI-assisted engineering skills, adjacent); heilcheng/awesome-agent-skills 6,519★ (directory); new entrants in the latest query are 0★ | pbakaus/impeccable 128,959★; tracked top blader/humanizer 82,944★ | pbakaus +341; blader +337; heydamir +291; Nutlope +174; erkamyaman +80; AIScientists +44; op7418 +42; miqdad +35; felipe +12; theclaymethod +3; qu-ai-wei +3; ste80 +3; dmmulroy +1; harshaneel +1; Eric-gui +1; MohamedAbdallah, Logiaweb, jalaalrd, misbahsy, asavvin-pixel, mshumer unchanged; self 1 | erkamyaman added a Rust port of its detector; pbakaus expanded CLI/live mode; blader released v5.0.2 with 26 patterns; no small missing rule that fits the zero-dependency scope, while #3-#7 and #10 already cover the large gaps | Logged peer changes; no code copied; no new issue because existing issues cover the large gaps |
| 2026-12-22 | PfauLabs/kotachi 5★ (K2-backed Kotlin linter for AI slop); rakhaviantoni/craftmotion 0★ (non-AI-slop interaction patterns); adjacent backnotprop/pstack 8,697★ (+147) | pbakaus/impeccable 129,352★; tracked top blader/humanizer 83,312★ | pbakaus +393 (129,352); heydamir +369 (32,691); blader +368 (83,312); erkamyaman +258 (5,004, crossed 5k); Nutlope +224 (71,937); op7418 +63 (25,363); AIScientists +46 (7,886); miqdad +36 (11,733); felipe +12 (1,266); qu-ai-wei +11 (1,178); ste80 +9 (1,438); dmmulroy +8 (6,801); harshaneel +2 (682); theclaymethod +1 (1,374); Logiaweb +1 (146); jalaalrd +1 (678); MohamedAbdallah 215, misbahsy 111, asavvin-pixel 98, mshumer 577, Eric-gui 1 unchanged; self 1 | erkamyaman shipped detector precision fixes (slop-gradient, count-up, focus-removed, heavy-weight, gradient-text); miqdad added pixel checks and a Hermes plugin; blader quiet since v5.0.2; no small missing rule in our zero-dependency docs/code audit scope; large gaps stay in #3-#7 and #10 | Logged peer changes; fixed stale test count in README and launch checklist; no code copied; no new issue |
| 2026-12-23 | Tsuikyu/design_skills_for_llm 0★ (AI slop design skill for Muse and Codex); latest query entrants remain 0-1★; adjacent backnotprop/pstack 8,930★ (+233) | pbakaus/impeccable 129,959★; tracked top blader/humanizer 83,754★ | pbakaus +607 (129,959); blader +442 (83,754); heydamir +428 (33,119); Nutlope +289 (72,226); erkamyaman +119 (5,123); op7418 +95 (25,458); AIScientists +68 (7,954); miqdad +57 (11,790); qu-ai-wei +14 (1,192); ste80 +11 (1,449); felipe +9 (1,275); theclaymethod +6 (1,380); dmmulroy +5 (6,806); jalaalrd +5 (683); harshaneel +1 (683); mshumer +1 (578); Logiaweb +1 (147); MohamedAbdallah 215, misbahsy 111, asavvin-pixel 98, Eric-gui 1 unchanged; self 1 | erkamyaman continued clickable-div precision fixes; miqdad released v4.1.5 with pixel crop and link validation; felipebasurto released 2.0.0 as a single-mode skill with a layout pass; pbakaus shipped journeys fixes; blader quiet since v5.0.2; no small missing check in our zero-dependency docs/code audit scope; large gaps stay in #5 and #7 | Logged peer changes; README first screen refreshed in follow-up `30857a8`; shipped #3, #4, #6, #10 (SARIF, Spanish/Chinese sets, Tailwind v4 UI rules); no code copied |

## Rules

- Ideas from peers are fine. Copying their code or prose verbatim is not; respect each license and attribute any adapted pattern.
- Never claim "better" in public copy without a specific, checkable comparison (capability present, test passing, command working).
- Small, verifiable improvements (a missing check, a docs correction, a test, a comparison row with a source) can be implemented in the same daily run, with tests and audits run before commit.
- Larger features become issues in this repo with the right label, then wait for a contributor or a release window.
- Do not chase every rival feature. Only close gaps that make the unified skill and audit CLI measurably more useful.
