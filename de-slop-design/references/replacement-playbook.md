# Replacement Playbook

Removing tells leaves gaps. This playbook gives the deliberate replacements: type, colour, layout, motion, imagery, buttons. Choose from it for reasons, not by rotation.

## 0. Start from the brand, not the template

Answer in one line each before touching styles:
1. **Who is it for, and what do they do on this page?** (compare, sign up, read, buy)
2. **Three adjectives** the brand should feel like, and three it must not.
3. **One reference** the user likes (a site, a print piece, a product) and what exactly they like about it.
4. **What real assets exist?** logo, product screenshots, photography, real customers, real numbers.

If you cannot ask, infer from the existing copy and assets and state the assumption in the report.

## 1. Typography

### Rules
- Two families maximum (one can be a single family used in two roles). One display, one text, plus mono only if code appears.
- A real scale: pick a ratio (1.2 minor third for dense UI, 1.25-1.333 for marketing), 5-6 steps, in tokens.
- Body 16-18px, line-height 1.5-1.65; headings 1.05-1.25; measure 60-75ch.
- Weight contrast over size contrast: use 2-3 weights, not 6.
- Set headlines in one style. No mixed italic word.

### Pairing approach (choose by brand character)
All below are open-licence families available from Google Fonts or Fontsource. Check licence for your use.

| Character | Display | Text | Notes |
|---|---|---|---|
| Neutral product / SaaS | Inter Tight or Geist | Inter or Geist | single-family systems read cleaner than a random serif accent |
| Editorial / publication | Source Serif 4 or Newsreader | Source Sans 3 | use real serif for body if long-form |
| Technical / developer | IBM Plex Sans | IBM Plex Mono for code | cohesive superfamily |
| Humanist / friendly | Figtree or Nunito Sans | same family | rounded forms, keep weights moderate |
| Industrial / bold | Archivo (width axis) or Barlow Condensed | Archivo | strong headlines, tight tracking |
| Institutional / trust | Merriweather or Literata | Source Sans 3 | readable, sober |

Avoid choosing from the "generator list" (Instrument Serif, Fraunces, Playfair Display, Space Grotesk, DM Serif Display) unless the brand chose it.

### Implementation
```css
:root{
  --font-display: "Source Serif 4", Georgia, serif;
  --font-text: "Source Sans 3", system-ui, -apple-system, "Segoe UI", sans-serif;
  --step--1: clamp(.83rem, .8rem + .15vw, .9rem);
  --step-0:  clamp(1rem, .95rem + .25vw, 1.125rem);
  --step-1:  clamp(1.25rem, 1.1rem + .6vw, 1.5rem);
  --step-2:  clamp(1.56rem, 1.3rem + 1.2vw, 2.25rem);
  --step-3:  clamp(2rem, 1.5rem + 2.5vw, 3.5rem);
}
```
Self-host or use `font-display: swap`, subset to needed weights, and remove the old font from every loader.

## 2. Colour

### Token structure
- **Neutral ramp** (9-11 steps) in one hue with tiny chroma.
- **One accent** (plus hover/active). A second accent only with a stated job.
- **Semantic** colours (success, warning, danger) only where the UI needs them.
- Dark mode: derive, do not invert.

### Replacing a cream background
1. Take the accent hue `H`.
2. Surface: `oklch(98.5-99.5% 0.003-0.006 H)`. Raised: `oklch(96-97% 0.006 H)`. Border: `oklch(90% 0.01 H)`. Ink: `oklch(18-22% 0.02 H)`.
3. If the brand really is warm, choose a hue and chroma on purpose and record it in the brand notes.

### Replacing a glow or gradient hero
- Flat `--surface` with strong type; or
- A real product screenshot at full contrast with a hairline border and soft, single-direction shadow; or
- Photography with a clear subject, cropped with intent; or
- A simple geometric brand graphic made from the logo's shapes.

### Dark mode without neon slop
Instead of pure `#000000` with `#8b5cf6` glow borders, derive dark neutrals from the brand hue `H`:
```css
[data-theme="dark"] {
  --surface: oklch(15% 0.012 250);
  --surface-2: oklch(19% 0.014 250);
  --border: oklch(29% 0.016 250);
  --ink: oklch(93% 0.008 250);
  --ink-muted: oklch(72% 0.012 250);
  --accent: oklch(68% 0.14 250);
}
```

### Contrast
Body text 4.5:1, large text 3:1, UI components 3:1. Verify with the checklist commands.

## 3. Layout: breaking the template

Generated pages are a centered stack of near-identical sections. Vary the structure:

| Instead of | Use |
|---|---|
| Icon-card trio | Annotated screenshot; two-column definition list; one featured item with compact list; table |
| Cards for everything | Hairline-separated rows; columns; whitespace; typographic grouping |
| Centered hero + two buttons | Left-aligned headline with product visual to the right; or text-only hero with a strong lede and one CTA |
| Logo wall | Real customer logos only; otherwise omit. One real quote with name, role, company, and permission |
| Testimonial trio | One substantial case study excerpt with a real metric and link |
| Four-column footer of filler links | Only links that exist; short, grouped |
| Generic FAQ | Questions pulled from real support or sales calls |

### Section rhythm
Plan at least three distinct structures (e.g. split, list, full-bleed, table, single column prose). Vary vertical spacing intentionally: tighter inside a group, larger between groups. Let one section be dense and one be sparse.

### Grid and spacing
- 4px base, scale `4, 8, 12, 16, 24, 32, 48, 64, 96, 128`.
- One container width for text (`max-width: 68ch`) and one for layout (1120-1280px).
- Align to edges; avoid centering paragraph text.

### Replacing the card
```css
.row { display:grid; grid-template-columns: 12rem 1fr; gap: 1.5rem 3rem; padding-block: 2rem; border-top: 1px solid var(--border); }
```
Row = label on the left, content on the right. Readable, scannable, no boxes.

### Three drop-in section blueprints
1. **Split hero (replaces centered pill + glow + dual-CTA hero):**
   ```html
   <section class="hero">
     <div class="hero-copy">
       <h1>Bookkeeping for freelance translators</h1>
       <p>Invoice in any currency, track unpaid work, and export a tax summary your accountant can read.</p>
       <a class="btn-primary" href="/signup">Start a free month</a>
     </div>
     <figure class="hero-media">
       <img src="/img/invoice-editor.webp" width="1200" height="820" alt="Multi-currency invoice editor showing frozen EUR/USD rate" />
     </figure>
   </section>
   ```
   ```css
   .hero { display:grid; grid-template-columns: minmax(0, 1fr) minmax(0, 1.15fr); gap: 3rem; align-items:center; }
   @media (max-width: 820px) { .hero { grid-template-columns: 1fr; } }
   ```
2. **Annotated feature ledger (replaces 3-column icon-card trio):**
   One left-column heading + summary (`max-width: 34ch`), paired with a right-column stacked `<dl>` separated by `1px solid var(--border)` rules.
3. **Dense comparison / spec table (replaces vague card grids):**
   Real column headers, concrete constraints (file size, latency, supported formats, pricing), and `font-variant-numeric: tabular-nums`.

## 4. Buttons and links

- One primary style (filled), one secondary (outline or text link), consistent radius.
- No trailing icons by default. Allow `↗` only for external links, a chevron only for disclosures.
- Labels are verbs that say what happens: "Start a free month", "Export CSV". Not "Learn more" repeated.
- Focus-visible ring defined; minimum 44px touch target on mobile.

## 5. Icons and imagery

- One icon family, one stroke weight, one size grid. Prefer text labels over icons when the icon is ambiguous.
- Real screenshots beat mock UIs. If the product has no UI yet, use a clean diagram or omit.
- Photography: real, relevant, consistent treatment. No stock images of laptops and people high-fiving.
- Always provide `alt` text and explicit `width`/`height`; compress and serve modern formats.

## 6. Motion

Default: none. Add motion only when it explains a state change or direction (menu opening, toast arriving, chart drawing).
- Duration 120-250ms, ease-out for entrances, ease-in for exits.
- No scroll-triggered fades. No parallax. No looping decorative animation.
- Always honour `prefers-reduced-motion`.

## 7. Social proof and status (truthful versions)

| Slop | Honest replacement |
|---|---|
| "Trusted by 10,000+ teams" | Nothing, or "Used by <real named customers>" with permission |
| "99.9% uptime" | Link to the real status page with the real number and period |
| "4.9★ rating" | Link to the actual review page with the count |
| Pulsing "available" dot | Plain text "Booking for March" if true, with a date |
| Fake testimonial cards | One real quote, or none |
| "Join thousands…" | A concrete invitation: "Join the waitlist: 212 people so far" only if true and kept in sync |

## 8. Guard against swapping slops

Before finishing, ask of each replacement: *Is this another default?* Red flags: purple/indigo gradient, glass cards, bento grid for everything, emoji bullets, dark mode with neon accents, gradient mesh, "floating" 3D blobs, marquee logo strips, animated number counters, infinite scrolling tickers.
