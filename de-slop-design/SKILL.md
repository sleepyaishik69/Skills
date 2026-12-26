---
name: de-slop-design
description: Audit and replace "AI slop" design tells in vibe-coded websites and UIs (20 core tells + 8 bonus tells): arrows on every button, eyebrows, cream backgrounds, hero glows, fake stats, scroll fades, icon-card trios, marquee strips, and generic copy. Use when reviewing, polishing, rescuing, or linting AI-generated front-ends.
license: MIT
metadata:
  version: "1.1.0"
  category: frontend-design
---

# De-Slop Design

Vibe-coded sites share a recognisable template because models reach for the same defaults every time. This skill audits source code and rendered pages, establishes a deliberate replacement system, refactors the UI in small reviewable passes, and verifies visual, accessibility, and truthfulness guarantees without inventing facts.

## When to use

Use when the user:
- asks to "fix", "polish", "clean up", "humanise" or "de-AI" a generated or templated site
- shares a screenshot, URL, or repo and says it feels generic, synthetic, or like "AI slop"
- wants a pre-launch design/copy audit or a visual quality pass on AI-assisted front-end code
- wants a CI lint gate (`scan.py` + SARIF) or portable rules (`assets/agent-rules.md`) to prevent regressions

Do not use for: greenfield brand-identity design from scratch (design the system first, then run this as a QA pass), pure backend refactors, or editing third-party UI library internals.

## Modes

Choose the mode that matches the request; default to `fix` when ambiguous:

| Mode | Trigger | Output / Action |
|---|---|---|
| `audit` | "audit only", "review this", "what looks off?" | Run `scan.py`, inspect rendered/markup structure, deliver `references/report-template.md` (A). **Do not edit files.** |
| `fix` *(default)* | "de-slop this", "polish my site", "fix AI tells" | Full 6-phase pass: Scope → Audit → Replacement System → Fix → Verify → Change Summary. |
| `copy-pass` | "rewrite the copy", "fix AI voice" | Focus on signs `#8`, `#16`, `#17`, `#18`, `B3`, `B8` using `references/copywriting.md`. Keep layout/CSS untouched. |
| `system-reset` | "fix typography/colours", "no design tokens" | Extract or create CSS/Tailwind tokens (`references/replacement-playbook.md`) and align components before micro-fixes. |
| `ci-gate` | "add CI check", "prevent slop in PRs" | Add GitHub Actions (`--fail-on high` or `--format sarif`) and install `assets/agent-rules.md`. |

## Principles

1. **Defaulted vs. chosen.** A tell is slop only when it was an unthinking default, not a brand decision. One `↗` on an external link or one arrow on a primary stepper is fine; arrows on every button is a tic.
2. **Replace, don't just delete.** Deleting a tell without a replacement decision (type scale, spacing rhythm, hairline rules, real copy) leaves a broken, bare page.
3. **Never invent facts.** Stats, logos, testimonials, customer counts, ratings, and uptime figures must come from the owner or verified repo data. If missing, remove the block or mark `TODO(owner)` and list it in the report.
4. **Context matters (Marketing vs. App UI).** Marketing pages overuse cards (`#7`) and 3-column grids (`#14`); dashboards and comparison tables legitimately use structured cards and grids for discrete data objects. Judge by information density and user task.
5. **Don't swap one slop for another.** See the anti-swap table below and `references/replacement-playbook.md`.
6. **Small, reviewable diffs.** Group edits logically by sign or section. Never break routing, data fetching, forms, auth, analytics, or accessibility attributes.

## Quick start

```bash
# 1. Zero-dependency heuristic audit (Python 3.8+)
python3 <skill-dir>/scripts/scan.py <project-dir> --exclude node_modules

# 2. Markdown report for PR comments / review
python3 <skill-dir>/scripts/scan.py <project-dir> --format markdown

# 3. GitHub Code Scanning (SARIF 2.1.0)
python3 <skill-dir>/scripts/scan.py <project-dir> --format sarif > deslop.sarif

# 4. CI regression gate (exit 1 on high-severity findings)
python3 <skill-dir>/scripts/scan.py <project-dir> --fail-on high
```

`<skill-dir>` is the folder containing this `SKILL.md`. If Python is unavailable, run the ripgrep patterns in `references/signs.md` manually.

## Workflow

### Phase 0: Scope and safety
- Identify the stack (HTML/CSS, React/Next, Vue/Nuxt, Svelte, Astro; Tailwind v3/v4, shadcn/ui, CSS Modules) and locate tokens, font loaders, and copy/content files (`references/framework-notes.md`).
- Check git status if available; work on a branch or clean working tree so visual diffs are easy to review.
- Ask once, briefly, only if unknown: brand constraints (colours/fonts to preserve), off-limits files, whether real metrics/testimonials exist, and audit-only vs. fix. If the user isn't available to answer, assume a neutral product brand, preserve existing brand assets, remove unverified metrics, and document assumptions in the report.

### Phase 1: Audit
1. Run `scripts/scan.py` on the source and content directories.
2. **Inspect the page by eye** (read the JSX/HTML and inspect rendered screenshots at `1440×900` and `390×844` if a browser tool is available):
   - Check the hero, one feature section, one social-proof/pricing section, and the footer.
   - Catch layout-level tells grep misses: centered-stack sameness, identical section padding, stock hero composition, and fake card trios (`#7`, `#14`).
3. Classify every finding: **slop** (fix), **intentional** (keep + add `deslop-ignore <id> : <reason>`), or **false positive** (skip).
4. For `audit` mode or large multi-page rewrites, present `references/report-template.md` (A) before editing.

### Phase 2: Decide the replacement system
Settle the minimum coherent system once, up front (`references/replacement-playbook.md`):
- **Type:** 1–2 families max (1 display + 1 text, or 1 cohesive superfamily), 5–6 step scale in tokens, 60–75ch measure.
- **Colour:** 1 neutral ramp tinted from the brand hue (`oklch`), 1 primary accent, semantic tokens only where needed. Explicit light/dark surface ladder.
- **Layout rhythm:** at least 3 distinct section structures (e.g. split hero, hairline definition rows, annotated screenshot, dense table) instead of repeated centered grids.
- **Voice:** first-hand, specific, falsifiable copy passing the competitor-swap test (`references/copywriting.md`).

### Phase 3: Fix (strict dependency order)
Apply fixes in this sequence so structural/truth changes happen before styling details:
1. **Truth & copy first:** `#17` (made-up stats), `#10` (fake live status), `B8` (stat counters), `B6` (fake logo marquees), `#8` / `#16` / `#18` / `B3` (AI-voice copy).
2. **Structure & layout:** `#14` (icon-card trio), `#7` (everything in a card), `#9` (arbitrary numbered sections), `#3` (overused eyebrows), `#15` (pills above `<h1>`), `B7` (fake window chrome).
3. **Typography:** `#12` (Instrument Serif), `#5` (one italic word in headline), `B5` (default generator pairings).
4. **Colour & surface:** `#4` (default cream), `#13` (coloured left borders), `#11` (hero glows/blobs), `B1` (gradient text / indigo-violet wash), `B2` (glassmorphism overuse).
5. **Detail & motion:** `#1` (button arrows), `#2` (dot separators), `#6` (sparkles), `#19` (scroll fades), `#20` (dithering/noise), `B4` (emoji bullets).

Clean up all dead leftovers after each pass: unused icon imports (`Sparkles`, `ArrowRight`, `Wand2`), orphaned `@keyframes`, unused Google Font `<link>` / `next/font` imports, empty positioning wrappers, and uninstalled unused animation packages.

### Phase 4: Verify
Complete `references/verification-checklist.md`:
- Re-run `scan.py --min-severity low`; every remaining hit must have a justified `deslop-ignore` comment. Run `scan.py --fail-on high` (exit 0).
- Run project build, typecheck, and lint.
- If a browser/screenshot tool is available, inspect `1440×900` desktop and `390×844` mobile to verify hierarchy, spacing, alignment, and zero horizontal overflow.
- Confirm content is visible with JS disabled (no stuck `opacity: 0`), WCAG AA contrast (`4.5:1` body, `3:1` large/UI), and `prefers-reduced-motion` support.

### Phase 5: Report
Deliver the concise Change Summary (`references/report-template.md` B): before/after verdict and score, fixed signs, intentionally kept items with reasons, files changed, `TODO(owner)` items needing real data, and one actionable next step.

## The 20 core signs + 8 bonus tells

| # | Sign | Default severity | One-line fix |
|---|---|---|---|
| 1 | Arrows on every button | med | Max one arrow, only where direction means something |
| 2 | Little dots between words | low | Use flex/grid gap, separate lines, or real lists |
| 3 | Overused eyebrows | med | Delete; keep at most one carrying real metadata |
| 4 | Cream backgrounds | med | Brand-tinted neutral token, true white, or true dark |
| 5 | One italic word in the headline | med | Set headline in one style; let copy carry emphasis |
| 6 | Sparkle icons | med | Remove, or use an icon depicting the actual feature |
| 7 | Everything in a card | low *(visual)* | Cards only for discrete objects; use hairline rows elsewhere |
| 8 | The word "quiet" | med | Rewrite with a concrete, falsifiable claim |
| 9 | Numbered sections | med | Keep numbers only for true sequential steps |
| 10 | Pulsing green dots | med / high | Remove or bind to a real live-status endpoint |
| 11 | Blurry glows behind the hero | med / high | Flat surface, real screenshot, photo, or geometric mark |
| 12 | Instrument Serif | high | Pick a type pairing for the brand and remove old loader |
| 13 | Coloured left borders | med | Tinted callout + icon, or typographic quote scale |
| 14 | Three icon cards in a row | low / med *(visual)* | Annotated screenshot, definition rows, or featured + list |
| 15 | Pills above the headline | med / high | Delete; put real launches in a top bar with a link |
| 16 | The word "real" | low | Cut it or name the specific measurable benefit |
| 17 | Made-up stats | high | Real sourced data or remove / `TODO(owner)`; never invent |
| 18 | Two-word sentences | med | Replace staccato fragments with one concrete sentence |
| 19 | Sections fading on scroll | med / high | Remove scroll-reveal; content visible by default |
| 20 | Dithering / grain overlays | med | Remove decorative texture or use real imagery |
| B1 | Gradient text / indigo-violet | med | One solid brand accent; ink-coloured headlines |
| B2 | Glassmorphism overuse | low | Limit `backdrop-blur` to sticky headers over content |
| B3 | AI-voice vocabulary | low | Plain verbs and product specifics (`references/copywriting.md`) |
| B4 | Emoji as feature icons | low | One consistent icon stroke set, or no icons |
| B5 | Default AI font pairings | info | Confirm deliberate intent; swap if defaulted |
| B6 | Infinite marquee / logo ticker | med | Static named customers with permission, or omit |
| B7 | Fake window chrome (3 dots) | low | Real product screenshot or clean technical diagram |
| B8 | Animated stat counters | med | Static, sourced numbers; no spinning fake counters |

Full detection regexes, exceptions, and before/after diffs: `references/signs.md`.

## Slop-for-slop guardrails

Never replace one cliché with another:
- Instrument Serif → Playfair Display / Fraunces ❌ (pick from `replacement-playbook.md` by brand character)
- Blurry purple hero glow → Neon dark mode + cyan gradient mesh ❌ (use derived neutrals + 1 solid accent)
- 3 icon cards → 4 icon cards or bento grid of empty boxes ❌ (vary section geometry)
- Fake metrics ("10,000+ users") → Vague puffery ("Enterprise-grade scale") ❌ (use concrete mechanics or `TODO(owner)`)

## Decision & scoring rubric

`scan.py` computes a verdict from triggered core signs:
- **Clean (0–1)** · **Light (2–4)** · **Moderate (5–9)** · **Heavy (10–14)** · **Severe (15–20)**
- **Severity priority:** *high* = breaks trust or defines the template (fake stats, fake live status, hero glows + Instrument Serif, scroll-hidden content, headline pills); *med* = clearly generic; *low* = slop when repeated or paired visually; *info* = verify intent.
- **When unsure:** keep the element, explain why, and avoid stripping a page down to unstyled HTML.

## Files

- `scripts/scan.py` — heuristic scanner (`text`, `markdown`, `json`, `sarif`, CI `--fail-on`, `deslop-ignore`)
- `scripts/selftest.py` — self-test suite verifying all rules, SARIF output, clean fixture, and suppressions
- `references/signs.md` — full 28-tell catalogue with detection patterns, exceptions, and code diffs
- `references/replacement-playbook.md` — typography, `oklch` light/dark colour systems, layout blueprints, motion
- `references/copywriting.md` — competitor-swap test, banned vocabulary, headline/CTA formulas
- `references/framework-notes.md` — Tailwind v3/v4, shadcn/ui, Next.js, Vue, Svelte, Astro, CSS-in-JS notes
- `references/verification-checklist.md` — automated, visual (`1440`/`390`), accessibility, and resilience checks
- `references/report-template.md` — Phase 1 audit and Phase 5 summary templates
- `assets/agent-rules.md` — condensed rules for `AGENTS.md`, Cursor, Windsurf, Copilot, Codex
- `assets/fixtures/` — `sloppy.html` and `clean.html` test pages
