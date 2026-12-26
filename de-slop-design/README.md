# de-slop-design

**Audit and replace 28 "AI slop" UI defaults in vibe-coded websites with deliberate typography, derived colour tokens, varied layout rhythm, and truthful copy.**

AI-generated front-ends look identical because models reach for the same unthinking defaults: arrows on every button, uppercase eyebrow labels above every heading, warm cream `#FAF7F2` backgrounds, Instrument Serif with one italicised word, blurred indigo hero glows, three-column icon-card grids, scroll-triggered fades, and invented metrics like `"10,000+ teams"` or `"99.9% uptime"`.

`de-slop-design` finds those tells, separates unthinking defaults from intentional brand choices, establishes a coherent replacement system, and verifies the refactored UI without inventing data or breaking behaviour.

## What's inside

| Component | Path | Purpose |
|---|---|---|
| **Agent Skill** | [`SKILL.md`](SKILL.md) + [`references/`](references/) | Six-phase audit, token replacement, refactoring, visual QA, and reporting workflow. |
| **Static Scanner** | [`scripts/scan.py`](scripts/scan.py) | Zero-dependency Python 3.8+ heuristic scanner detecting 20 core tells + 8 bonus tells across 4 output formats (`text`, `markdown`, `json`, `sarif`). |
| **Portable Rules** | [`assets/agent-rules.md`](assets/agent-rules.md) | Drop-in rule set for `AGENTS.md`, Cursor, Windsurf, Copilot, and Codex. |
| **Self-Test Suite** | [`scripts/selftest.py`](scripts/selftest.py) | Verifies all 20 core signs, bonus rules, SARIF output, clean-page zero false positives, and inline suppressions. |

---

## How it works

Removing tells without a replacement system leaves a page looking bare and broken. The skill follows a strict dependency-ordered pipeline:

```mermaid
flowchart LR
    P0["0. Scope & Safety<br/>Stack, tokens, git tree"] --> P1["1. Audit<br/>scan.py + 1440/390 visual review"]
    P1 --> P2["2. Token System<br/>Type scale, oklch palette, 3+ layouts"]
    P2 --> P3["3. Ordered Fix<br/>Truth -> Structure -> Type -> Surface -> Motion"]
    P3 --> P4["4. Verify<br/>Re-scan, build/lint, WCAG AA, no-JS"]
    P4 --> P5["5. Report & CI<br/>Change summary, TODOs, SARIF gate"]
```

### Operating modes

| Mode | When to use | Behaviour |
|---|---|---|
| `audit` | *"Audit this site for AI slop"* | Runs `scan.py` + visual/structural inspection and produces a report from [`report-template.md`](references/report-template.md). **No edits.** |
| `fix` *(default)* | *"De-slop this landing page"* | Executes all 6 phases: tokens, copy, layout restructuring, cleanup, and verification. |
| `copy-pass` | *"Remove the AI voice from copy"* | Targets `#8`, `#16`, `#17`, `#18`, `B3`, `B8` using [`copywriting.md`](references/copywriting.md) without touching CSS/layout. |
| `system-reset` | *"Fix typography & colour tokens"* | Establishes `--surface`, `--ink`, `--accent`, and a fluid type scale before component edits. |
| `ci-gate` | *"Block AI slop in pull requests"* | Adds GitHub Actions (`--fail-on high` or `--format sarif`) and installs `assets/agent-rules.md`. |

---

## Before & after example

| Area | Typical vibe-coded default | Deliberate replacement |
|---|---|---|
| **Hero** | `✨ Introducing v2.0` pill, blurred violet glow, *"Build faster quietly"*, dual `→` buttons | Specific `<h1>` (*"Bookkeeping for freelance translators"*), concrete subhead, one primary CTA, real product screenshot |
| **Social proof** | `"10,000+ teams · 99.9% uptime · 4.9★"` with pulsing green dot | Real sourced metrics with dates/links, named customer quote with permission, or omitted (`TODO(owner)`) |
| **Features** | Eyebrow `FEATURES` + 3 identical rounded cards (`01`, `02`, `03`) with icons | Two-column hairline definition list (`<dl>`), annotated screenshot, or dense spec table |
| **Palette & Type** | Hard-coded `#FAF7F2` cream + `Instrument Serif` + `#6366F1` gradients | Brand-derived `oklch` surface ramp + intentional pairing (`Source Serif 4` + `Source Sans 3`, `IBM Plex`, or `Inter`) |
| **Motion** | `whileInView` / `data-aos` hiding sections at `opacity: 0` | Visible by default without JS; transitions only for state changes, respecting `prefers-reduced-motion` |

---

## Install

### GitHub / Agent Skills (`SKILL.md`-compatible agents)

```bash
# Claude Code (per project)
git clone https://github.com/<your-username>/de-slop-design.git .claude/skills/de-slop-design

# Claude Code (global)
git clone https://github.com/<your-username>/de-slop-design.git ~/.claude/skills/de-slop-design

# Antigravity / generic Agent Skills directory
git clone https://github.com/<your-username>/de-slop-design.git .agents/skills/de-slop-design
```

Then ask your agent: *"Audit `src/` for AI slop and fix it."*

### Claude (claude.ai / Desktop / Cowork)
Download `de-slop-design.skill` from **Releases** and upload it under **Settings → Capabilities → Skills**.

### Other agents (Cursor, Windsurf, Copilot, Codex, Aider)
Copy [`assets/agent-rules.md`](assets/agent-rules.md) into `AGENTS.md`, `.cursor/rules/`, `.windsurfrules`, or `.github/copilot-instructions.md`. Keep `scripts/scan.py` in the repository if the agent has shell access.

---

## Standalone Scanner (`scripts/scan.py`)

Requires Python 3.8+ with zero external dependencies. Scans HTML, JSX/TSX, Vue, Svelte, Astro, MDX/Markdown, CSS/SCSS/Less, JS/TS, and content data files (`JSON`, `YAML`, `TOML`), automatically skipping build artifacts and lockfiles.

```bash
python3 scripts/scan.py .                                  # colourised terminal report
python3 scripts/scan.py src --format markdown > audit.md   # paste-ready PR comment
python3 scripts/scan.py src --format json > deslop.json    # structured JSON output
python3 scripts/scan.py src --format sarif > deslop.sarif  # GitHub Code Scanning SARIF 2.1.0
python3 scripts/scan.py . --only 1,3,12 --max-per-rule 25
python3 scripts/scan.py . --min-severity med --no-bonus
python3 scripts/scan.py . --exclude "*.stories.*" --exclude legacy
python3 scripts/scan.py --list                             # print all 28 rules + fixes
```

### Example output

```text
DE-SLOP SCAN v1.1.0
1 files scanned | 46 findings | 20/20 core signs triggered (+5 bonus) | verdict: Severe | score 99

[HIGH] #12 Instrument Serif  x1
       assets/fixtures/sloppy.html:8  body { background: #FAF7F2; font-family: 'Instrument Serif', serif; }
       fix: Pick a type pairing on purpose (see references/replacement-playbook.md).

[HIGH] #17 Made-up stats  x4
       assets/fixtures/sloppy.html:49  <p>Trusted by 10,000+ teams. 99.9% uptime. 3x faster. Loved by Sarah Chen.</p>
       fix: NEVER invent numbers. Replace with real data from the owner, or remove the section.
```

### CLI flags & exit codes

| Flag | Description |
|---|---|
| `--format {text,json,markdown,sarif}` | Output format (`text` default; `sarif` targets GitHub Code Scanning) |
| `--min-severity {info,low,med,high}` | Hide findings below severity floor (default: `low`; use `info` for `B5`) |
| `--only` / `--skip` | Comma-separated sign IDs to include or exclude (e.g. `1,3,B2`) |
| `--no-bonus` | Run only the 20 core signs |
| `--exclude` | Directory name or glob pattern to skip (repeatable) |
| `--max-per-rule` | Maximum hit locations printed per sign in `text`/`markdown` (default: `8`) |
| `--fail-on {high,med,low,none}` | Exit `1` if any finding meets or exceeds this severity |
| `--list` | List every sign ID, default severity, and one-line fix |

Exit codes: `0` clean / below threshold, `1` findings at or above `--fail-on`, `2` invalid path or usage error.

### GitHub Actions CI + Code Scanning (SARIF)

```yaml
name: design-lint
on: [pull_request]
permissions:
  contents: read
  security-events: write

jobs:
  deslop:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.12"
      - name: Generate SARIF report
        run: python3 .claude/skills/de-slop-design/scripts/scan.py src --format sarif > deslop.sarif
      - name: Upload SARIF to GitHub Security
        uses: github/codeql-action/upload-sarif@v3
        with:
          sarif_file: deslop.sarif
      - name: Fail PR on high-severity slop
        run: python3 .claude/skills/de-slop-design/scripts/scan.py src --fail-on high
```

### Suppressing intentional uses

When a design choice is deliberate (for example, warm paper tones mandated by a brand guide, or an external `↗` link), annotate it inline:

```html
<!-- deslop-ignore 4 : cream is the printed-catalogue brand colour per brand guide -->
{/* deslop-ignore-next-line 1 */}
<a href="https://example.com">Open docs ↗</a>
```

Omit rule IDs (`/* deslop-ignore */`) to suppress every sign on that line. Keep suppressions rare and always include a reason.

---

## Complete Catalogue (20 Core + 8 Bonus Tells)

### Core signs

| # | Sign | Default severity | Fix summary |
|---|---|---|---|
| **1** | Arrows on every button | `med` | Keep at most one arrow where direction or an external link is meaningful |
| **2** | Little dots between words | `low` | Use flex/grid `gap`, separate lines, or semantic lists |
| **3** | Overused eyebrows | `med` | Remove from headings; keep at most one carrying real category/date info |
| **4** | Cream backgrounds | `med` | Use a brand-derived `oklch` neutral token, true white, or true dark |
| **5** | One italic word in the headline | `med` | Set headlines in one consistent style; let wording carry emphasis |
| **6** | Sparkle icons | `med` | Remove decorative sparkles; label capabilities clearly |
| **7** | Everything in a card | `low` *(visual)* | Reserve cards for discrete objects; use hairline dividers elsewhere |
| **8** | The word "quiet" | `med` | Rewrite with a concrete, falsifiable product statement |
| **9** | Numbered sections | `med` | Keep `01/02/03` only for real sequential steps |
| **10** | Pulsing green dots | `med` / `high` | Remove fake availability dots or wire to real status state |
| **11** | Blurry glows behind the hero | `med` / `high` | Replace with a flat token surface, real product UI, or deliberate graphic |
| **12** | Instrument Serif | `high` | Choose typography from the brand's character and remove old font loaders |
| **13** | Coloured left borders | `med` | Use tinted callout surfaces + icon, or typographic quote scale |
| **14** | Three icon cards in a row | `low` / `med` *(visual)* | Replace with an annotated screenshot, hairline `<dl>`, or featured + list |
| **15** | Pills above the headline | `med` / `high` | Delete; move time-sensitive launches to a slim top bar with a real link |
| **16** | The word "real" | `low` | Cut filler (*"real results"*) or state the measurable outcome |
| **17** | Made-up stats | `high` | Replace with verified owner data or remove / mark `TODO(owner)` |
| **18** | Two-word sentences | `med` | Replace staccato fragments (*"Fast. Simple. Yours."*) with a real sentence |
| **19** | Sections fading on scroll | `med` / `high` | Keep content visible without JS; respect `prefers-reduced-motion` |
| **20** | Dithering / grain overlays | `med` | Remove decorative noise/halftone filters or pair with real imagery |

### Bonus tells

| ID | Tell | Default severity | Fix summary |
|---|---|---|---|
| **B1** | Gradient text / default indigo-violet | `med` | Use one solid brand accent; keep headings in ink colour |
| **B2** | Glassmorphism overuse | `low` | Restrict `backdrop-blur` to sticky headers over scrolling content |
| **B3** | AI-voice vocabulary | `low` | Cut *elevate, seamless, leverage, supercharge, unlock, next-gen* |
| **B4** | Emoji as feature icons | `low` | Use one consistent icon stroke weight or plain text |
| **B5** | Default AI font pairings | `info` | Confirm deliberate choice for `Fraunces`, `Playfair Display`, `Space Grotesk`, `DM Serif` |
| **B6** | Infinite marquee / logo ticker | `med` | Replace scrolling logo strips with static named logos (with permission) or omit |
| **B7** | Fake window chrome (3 dots) | `low` | Swap traffic-light dot mockups for a real screenshot or technical diagram |
| **B8** | Animated stat counters | `med` | Verify numbers are real and render statically with `tabular-nums` |

---

## Limits (read before deploying)

- **Heuristic scanner:** `scan.py` flags code patterns, not overall visual taste. Card overuse (`#7`), 3-column trios (`#14`), and section-rhythm sameness always require reading the rendered page at desktop (`1440px`) and mobile (`390px`).
- **Hit != error:** Context matters. Dashboards legitimately use card grids; stationery or bakery brands may intentionally use warm cream surfaces. Suppress deliberate choices with `deslop-ignore`.
- **Never fabricates proof:** The skill removes invented social proof or flags `TODO(owner)`. It never replaces one made-up number with another.

---

## Verify the install

```bash
python3 scripts/selftest.py
# PASS sloppy.html: all 20 core signs detected (+5 bonus)
# PASS sarif output: 46 results
# PASS clean.html: zero findings
# PASS suppression comments honoured
```

## Repository structure

```text
de-slop-design/
├── SKILL.md                          # Operating modes, 6-phase workflow, guardrails
├── README.md                         # Documentation & CI setup
├── LICENSE                           # MIT
├── .gitignore
├── scripts/
│   ├── scan.py                       # Zero-dep scanner (text, md, json, sarif)
│   └── selftest.py                   # Automated rule & SARIF verification
├── references/
│   ├── signs.md                      # Full 28-tell catalogue with before/after code
│   ├── replacement-playbook.md       # Type scale, oklch light/dark tokens, section blueprints
│   ├── copywriting.md                # Specificity test & copy rewrite rules
│   ├── framework-notes.md            # Tailwind, shadcn/ui, Next.js, Vue, Svelte, Astro notes
│   ├── verification-checklist.md     # Automated, visual, a11y, and resilience QA
│   └── report-template.md            # Audit & change-summary Markdown templates
└── assets/
    ├── agent-rules.md                # Portable rules for non-skill coding agents
    └── fixtures/
        ├── sloppy.html               # Positive test fixture
        └── clean.html                # Negative test fixture
```

## Contributing

To add a new tell:
1. Add a `Rule(...)` in [`scripts/scan.py`](scripts/scan.py).
2. Add a trigger example in [`assets/fixtures/sloppy.html`](assets/fixtures/sloppy.html) and verify [`assets/fixtures/clean.html`](assets/fixtures/clean.html) stays clean.
3. Document detection, exceptions, and before/after code in [`references/signs.md`](references/signs.md) and [`SKILL.md`](SKILL.md).
4. Run `python3 scripts/selftest.py`.

## License

MIT — see [`LICENSE`](LICENSE).
