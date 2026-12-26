# Anti-Slop Design Rules (paste into AGENTS.md, CLAUDE.md, .cursor/rules, .windsurfrules, copilot-instructions.md)

When generating or editing UI, avoid these generic "AI slop" defaults unless the project's brand guide explicitly requires them. If unsure, choose the plainer option.

## Never
1. Put arrows (→, ArrowRight) on every button. At most one, only where direction matters.
2. Separate words with little dots (· •) in metadata, taglines or footers; use spacing or real dividers.
3. Add small uppercase tracked "eyebrow" labels above headings. Use at most one per page, and only if it carries information.
4. Use cream / warm off-white page backgrounds as a default. Derive neutrals from the brand hue, or use white or near-black.
5. Italicise one word inside a headline. One style per headline.
6. Use sparkle icons or ✨.
7. Wrap everything in rounded bordered shadowed cards. Use cards only for discrete objects.
8. Write "quiet", "quietly", or "real" (as in "real results") as filler.
9. Number sections (01, 02, 03) unless they are true sequential steps.
10. Show pulsing green "live/available" dots unless wired to real status.
11. Place blurred gradient glows or blobs behind the hero.
12. Use Instrument Serif (or other "generator default" fonts) unless specified. Choose type for the brand.
13. Use coloured left borders (border-l-4) for callouts or quotes.
14. Build a three-column row of icon + title + blurb cards. Use a real screenshot with captions, a list, or a featured item.
15. Put a pill/badge above the headline ("New", "Now in beta", "Introducing…").
16. Write two-word or one-word fragment sentences in sequence ("Fast. Simple. Yours.").
17. **Invent statistics, user counts, uptime, ratings, logos or testimonials.** Use real data supplied by the owner or leave a visible TODO.
18. Fade or slide sections in on scroll. Content must be visible by default; honour prefers-reduced-motion.
19. Add dithering, halftone, noise or grain textures for "craft".
20. Use gradient text, default indigo-violet gradients, glassmorphism on everything, or emoji as feature icons.
21. Add infinite scrolling logo marquees, fake browser-window mockups with traffic-light dots, or spinning number counters.

## Always
- Define design tokens (colour, type scale, spacing, radius) once and reuse them.
- Use two type families maximum and a real type scale.
- Vary section structure; avoid a centered stack of identical sections.
- Write specific copy: the sentence should only be true of this product.
- Use real screenshots and photography, or omit imagery.
- Keep contrast at WCAG AA, visible focus states, and semantic headings.
- Mark any placeholder content as `TODO(owner)`.

## Check
Run `python3 <path>/de-slop-design/scripts/scan.py src --fail-on high` before finishing UI work, if the script is available.
