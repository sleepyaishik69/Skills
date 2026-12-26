# Report Templates

## A. Audit report (Phase 1)

```markdown
# De-Slop Audit: <project or page>

**Date:** <date>  **Scope:** <paths / URLs>  **Stack:** <framework, CSS approach>
**Verdict:** <Clean | Light | Moderate | Heavy | Severe>  **Signs triggered:** <n>/20 (+<m> bonus)

## Summary
<2-3 sentences: what defines the generated look here; the most damaging items (usually fake stats, hero glow + serif, card/eyebrow template).>

## Findings
| # | Sign | Severity | Hits | Verdict | Planned fix |
|---|------|----------|------|---------|-------------|
| 17 | Made-up stats | high | 4 | slop | Remove stat row; request real figures |
| 12 | Instrument Serif | high | 2 | slop | Replace with <pairing>; remove loader |
| 4 | Cream background | med | 7 | slop | Replace with token `--surface` |
| 1 | Arrows on buttons | med | 9 | slop | Keep on one primary CTA only |
| … | … | … | … | … | … |

## Visual review notes
- Hero: …
- Section rhythm: …
- Social proof: …
- Mobile: …

## Needs input from owner
- [ ] Real customer logos / permission
- [ ] Real metrics and sources
- [ ] Brand colours / fonts (if any)

## Proposed replacement system
- Type: <display> + <text>
- Colour: surface `…`, ink `…`, accent `…`
- Layout: <section structures>
```

## B. Change summary (Phase 5)

```markdown
# De-Slop: Change Summary

**Result:** <before verdict> → <after verdict> (<n> → <k> signs)

## Fixed
- **#17 Made-up stats:** removed stat row from `Hero.tsx`; testimonials section removed pending real quotes.
- **#12 Instrument Serif:** replaced with Source Serif 4 + Source Sans 3 in `layout.tsx`, removed from `tailwind.config`.
- …

## Kept on purpose
- **#1** one arrow on primary CTA (`Header.tsx`): external-link affordance.
- **#4** cream surface: specified in brand guide (`deslop-ignore` added).

## Files changed
<list or count>

## Open items for you
- [ ] Provide real figures + sources for the metrics section (currently hidden)
- [ ] Supply screenshots for the features section (placeholder layout in place)

## Verification
- Scan: <n> intentional hits remaining, `--fail-on high` passes
- Build/lint/typecheck: pass
- Screenshots: before/after at 1440 and 390
- A11y: contrast AA verified on key pairs; reduced-motion honoured

## Suggested next step
<one: e.g. add CI gate, or a copy pass with the owner>
```

## Style notes
- Be brief; the table carries the detail.
- State assumptions (e.g. "no brand guide found; assumed neutral product brand").
- Never claim verification you did not perform; list what you could not run.
