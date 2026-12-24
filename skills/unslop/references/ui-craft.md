# UI & Frontend Craft Playbook (Anti-UI-Slop)

Synthesizes patterns from `pbakaus/impeccable`, `Leonxlnx/taste-skill`, and `anthropics/skills` (`frontend-design`).

## 1. The 5 Dominant AI UI Clichés to Reject

Unless the user's explicit brief asks for one of these, do not spend creative freedom on default LLM aesthetics:

1. **The SaaS Card Kit**: Everything chopped into identical rounded cards (`rounded-xl`), nested cards inside cards, soft `rgba(0,0,0,0.1)` shadows on every container, and rounded-square icon tiles stacked above every heading.
2. **Default Font & Gradient Crutch**: Inter/Roboto everywhere with purple-to-blue gradients, gradient headline text, or decorative glassmorphism blur serving no visual hierarchy.
3. **Template Chrome**: Tracked-out ALL-CAPS eyebrow labels above every section heading, `01 / 02 / 03` numbering on non-sequential content, middle-dot meta strings (`A · B · C`), and `→` appended to every button or link.
4. **Generic "Tasteful AI" Presets**: Warm cream (`#F4F1EA`) + serif + terracotta accent (`#D97757`), or near-black (`#0B0B0B`) + acid green/vermilion applied regardless of domain.
5. **Hero-Metric Boilerplate**: Big hero number + small label + 3 supporting stat cards + generic SVG blob or sparkline standing in for real product UI or photography.

**Rule of Brief Priority**: If the user's brief or existing `DESIGN.md` explicitly mandates a specific palette, font, or layout, follow the brief.

## 2. Choose Mode & Ground in the Subject

Pick the surface mode before writing CSS or layout code:

| Mode | Examples | Priority |
|---|---|---|
| **Persuade** | Landing pages, marketing, pricing | Clear value prop above the fold, real product UI or photography, single dominant CTA, distinctive visual world. |
| **Operate** | SaaS apps, dashboards, admin tools, forms | Scanability, keyboard efficiency, consistent component tokens, dense clarity over decoration. |
| **Read** | Docs, articles, changelogs, knowledge bases | 65-75ch measure, strong typographic hierarchy, scannable TOC/anchors, calm contrast. |
| **Experience** | Portfolios, galleries, interactive demos | The artifact leads; chrome recedes; one memorable authored interaction. |

Before coding, write a 4-line design plan:
1. **Palette**: 4-6 named hex tokens (background, surface, ink, muted-ink, accent, border) grounded in the domain.
2. **Typography**: 1-2 deliberate font families with clear scale/weight steps (never random system fallbacks for display type).
3. **Layout**: Screen-by-screen structure with explicit alignment (avoid centering everything by default).
4. **One Bold Element**: Pick one place to spend visual boldness; keep everything else quiet.

## 3. Craft Floor (Non-Negotiable Quality Baseline)

Every shipped interface must meet these engineering and visual minimums:

- **Contrast**: Body text and placeholders >= **4.5:1**; large text and UI controls >= **3:1**. On colored surfaces, tint secondary text from that surface's hue/foreground rather than dull `#888` gray.
- **Typography**:
  - Body line length **65-75 characters** (`max-width: 65ch` to `75ch`).
  - Tracking floor `-0.04em` (tight display headings work best around `-0.02em` to `-0.03em`).
  - Use `font-variant-numeric: tabular-nums` on tables, metrics, prices, and timers.
  - Never accent a single random word inside a headline with italic + gradient color as a substitute for strong writing.
- **Spacing & Hierarchy**: Tight grouping inside related items; generous separation between sections; **more space above a heading than below it**. Equal left/right page margins.
- **Elevation**: Pick either a crisp 1px border OR a subtle offset shadow—never stack a 1px border under a wide soft shadow. Ban one-sided accent bars down the left edge of rounded cards.
- **Interactive States**: Every clickable or data-bound component handles **default, hover, focus-visible, active/pressed, disabled, loading, empty, and error** states.
- **No placebo controls**: Every button, toggle, search field, and filter must perform its real action or be visibly disabled with a reason. Never ship decorative controls that look interactive and do nothing.
- **Motion Restraint**: Prefer one authored page-load or interaction moment over identical fade-and-slide-up animations on every section. Always respect `@media (prefers-reduced-motion: reduce)`.
- **Browser Chrome**: Style `::selection`, focus rings (`:focus-visible`), and underline offsets coherently with the palette.
- **Real Assets & Visuals**:
  - Never use Unicode emojis (`🚀`, `🔥`, `✨`) as UI icons—use one consistent SVG icon library or authored strokes.
  - Never ship Lorem Ipsum, `example@email.com` without clear fixture intent, or broken image grounds.
  - Show real product UI fragments or real domain-appropriate media instead of generic abstract blobs.

## 4. UX Copy Rules

Words in UI are navigation, not filler:
- **Action-first buttons**: *"Save changes"* or *"Create project"*, never vague *"Submit"* or *"Click here"*.
- **Consistent nouns**: If the button says *"Publish"*, the confirmation toast says *"Published"*.
- **Useful errors**: Name what failed and how to recover (*"Could not reach GitHub API (rate limit resets at 14:30). Retry in a minute."*). Never apologize (*"Oops! Something went wrong!"*).
- **Useful empty states**: Explain what belongs here and offer the primary action to create the first item.
- **Sentence case**: Default to sentence case for labels, headings, and buttons.

## 5. Review, Audit & Polish Loop

1. **Static slop scan**: Run `python scripts/unslop_audit.py --mode=ui src/` to catch banned defaults, hardcoded slop patterns, purple gradients inside Tailwind v4 `@theme` blocks, `font-sans` paired with an unloaded Inter font, decorative `animate-pulse` dots, clickable `div` elements without keyboard affordances, and missing reduced-motion guards.
2. **Critique pass** (UX & Visual):
   - Is the primary user job clear in 3 seconds?
   - Remove one unnecessary badge, border, divider, or card ("Chanel restraint").
   - Check every image/card for empty grounds or duplicate compositions.
3. **Technical audit pass** (P0 to P3):
   - P0: Broken layout, horizontal overflow at `390px` mobile width, unreadable contrast, inaccessible forms/focus traps.
   - P1: Missing empty/error/loading states, layout shift, missing `alt` or semantic landmarks.
   - P2-P3: Typography rhythm, tabular numerals, hover/press polish.
4. **Visual render check**: When a browser tool or dev server is available, verify rendered screenshots at both desktop (`1440px`) and mobile (`390px`) viewports and inspect the console for runtime errors.
