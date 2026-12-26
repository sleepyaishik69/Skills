# Verification Checklist

Run after fixes and before reporting. Check items off honestly; note any you could not run.

## 1. Automated
- [ ] `python3 scripts/scan.py <src> --min-severity low` shows only hits marked intentional (each with a `deslop-ignore` and reason).
- [ ] `python3 scripts/scan.py <src> --fail-on high` exits 0.
- [ ] Build passes (`npm run build` / `pnpm build` / framework equivalent).
- [ ] Typecheck and lint pass; unused imports removed (`Sparkles`, `ArrowRight`, motion libs).
- [ ] Unused dependencies removed if the last usage was deleted (e.g. `framer-motion`, `aos`).

## 2. Visual (use a browser/screenshot tool if available)
Before and after screenshots at 1440px and 390px.
```bash
# Playwright CLI (installs browsers on first use)
npx playwright screenshot --viewport-size=1440,900 --full-page http://localhost:3000 after-desktop.png
npx playwright screenshot --viewport-size=390,844 --full-page http://localhost:3000 after-mobile.png
```
- [ ] Hero has a clear focal point and hierarchy without the removed decoration.
- [ ] Sections differ in structure; no wall of identical centered blocks.
- [ ] No orphaned spacing where components were removed.
- [ ] No horizontal scroll on mobile; text wraps cleanly.
- [ ] Imagery loads and has reserved space (no layout shift).

## 3. Accessibility
- [ ] Text contrast: 4.5:1 body, 3:1 large text and UI. Check key pairs (text on surface, text on accent, muted text).
- [ ] Focus ring visible on links and buttons; keyboard order matches visual order.
- [ ] Heading levels are sequential (one `h1`).
- [ ] `prefers-reduced-motion` respected by any remaining animation.
- [ ] Icon-only controls have accessible names; decorative icons are `aria-hidden`.
```bash
npx @axe-core/cli http://localhost:3000        # quick axe pass
npx lighthouse http://localhost:3000 --only-categories=accessibility,performance --view
```

## 4. Resilience
- [ ] With JavaScript disabled, all content is readable (no `opacity: 0` waiting for JS).
- [ ] Print or "reader view" shows the content.
- [ ] No console errors after removing scripts or fonts; no 404 for deleted font/asset URLs.

## 5. Truthfulness
- [ ] No invented numbers, logos, customer names, quotes or ratings remain.
- [ ] Every remaining statistic has a named source or is linked to one.
- [ ] Any placeholder is visibly marked `TODO(owner)` and listed in the report.
- [ ] Status indicators reflect real state or are removed.

## 6. Scope discipline
- [ ] Diff touches presentation and copy only (no routing, data, auth, form, analytics changes).
- [ ] Brand assets and design-system files were not altered unless requested.
- [ ] Changes are grouped logically (one commit per sign or component if committing).

## 7. Regression guard (optional, recommended)
Add to CI:
```yaml
- name: De-slop gate
  run: python3 .claude/skills/de-slop-design/scripts/scan.py src --fail-on high
```
Or add the rules from `assets/agent-rules.md` to the repo's agent instructions so future generated code avoids the tells.
