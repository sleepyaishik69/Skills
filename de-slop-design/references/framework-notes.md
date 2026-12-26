# Framework Notes

Stack-specific details for applying the fixes safely. Always read the project's own conventions first.

## Tailwind CSS
- **Tokens:** put colours, fonts and radii in `tailwind.config` (v3) or `@theme` (v4), then use semantic classes (`bg-surface`, `text-ink`) instead of raw palette classes.
  ```css
  /* Tailwind v4 */
  @theme {
    --color-surface: oklch(99% .004 250);
    --color-ink: oklch(20% .02 250);
    --color-accent: oklch(52% .17 250);
    --font-display: "Source Serif 4", Georgia, serif;
  }
  ```
- **Search patterns:** `uppercase tracking-widest`, `rounded-2xl border shadow`, `blur-3xl`, `border-l-4`, `animate-pulse`, `bg-clip-text text-transparent`, `from-indigo-`.
- **Cleanup:** remove unused `keyframes`/`animation` entries from the config; purge deleted classes from `safelist`.
- Prefer composing with `@apply` sparingly; extract repeated patterns into components, not utility strings.

## shadcn/ui and Radix
- `Card`, `Badge`, `Button` are defaults that encourage signs 7, 15 and 1. Do not rewrite the library files lightly; override via variants or className at usage sites, or adjust the tokens in `globals.css`.
- Typical edits: set `--radius`, change `--primary`, remove the `Badge` above `h1`, drop `Card` wrappers for plain sections.
- Remove `lucide-react` imports you no longer use (`Sparkles`, `ArrowRight`, `Wand2`). Run the linter to catch leftovers.

## Next.js (App Router)
- Fonts live in `app/layout.tsx` via `next/font/google` (or `next/font/local`). Remove `Instrument_Serif` there and from any CSS variable bindings; update `className` on `<html>`.
- Motion libraries: search `framer-motion` / `motion/react` for `whileInView`, `initial={{ opacity: 0 ...` and remove wrappers; if `motion` is then unused, uninstall it.
- Server components: do not add `use client` just to remove an animation wrapper; converting back to plain elements usually lets the component become a server component again.
- Images: use `next/image` with `width`/`height` for real screenshots.

## Plain HTML/CSS
- Move values into `:root` custom properties first, then replace hard-coded colours.
- Remove `<link>`/`@import` for unused Google Fonts.
- If scroll-reveal is JS-driven, delete the script and the `.reveal` CSS; check nothing relies on `opacity: 0` initial state.

## Vue / Nuxt
- Scroll animations often come from `@vueuse/motion`, `v-motion`, or AOS in `plugins/`. Remove the plugin registration as well as the directives.
- Fonts via `@nuxtjs/google-fonts` module config; update `nuxt.config`.

## Svelte / SvelteKit
- Look for `in:fly`, `in:fade` on every section, `use:inview`, and `svelte-inview`. Remove transitions on static content.

## Astro
- Check `<ViewTransitions />` (fine) vs custom reveal scripts in layouts. Font imports in `src/layouts` and `astro.config` (`fontProviders`).

## CSS-in-JS / styled-components
- Search template literals for `filter: blur(`, `border-left:`, `animation:`; the scanner reads `.ts/.tsx/.js` files.

## Content files (MD/MDX, JSON, YAML, CMS exports)
- Fake stats and AI vocabulary often live in content files, not components. Scan `content/`, `data/`, `locales/`. The scanner covers JSON/YAML/MD, excluding package manifests.

## Monorepos
- Run the scanner per app (`apps/web`) and shared UI package (`packages/ui`) so shared defaults (a `Badge`, a `Section` wrapper that adds eyebrows or fades) are fixed once.

## Things not to touch during a visual pass
Routing, data fetching, form handlers, auth, analytics, SEO metadata, accessibility attributes. If a fix seems to require changing them, stop and tell the user.

## Suppression convention
When keeping a tell on purpose, annotate so the scanner and teammates know it is intentional:
```html
<!-- deslop-ignore 4 : cream is the printed-catalogue brand colour per brand guide -->
```
```tsx
{/* deslop-ignore-next-line 1 */}
<a href={externalUrl}>Open in GitHub ↗</a>
```
```css
/* deslop-ignore 12 : display face specified in the 2025 brand guidelines */
```
