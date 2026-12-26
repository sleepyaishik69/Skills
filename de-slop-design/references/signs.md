# The Signs: Full Catalogue

For each sign: **Why it reads as slop**, **Detect** (ripgrep for manual use; `scan.py` automates these), **Fine when**, and **Fix** with code. Add `-g '*.{html,css,scss,js,jsx,ts,tsx,vue,svelte,astro,mdx}'` and exclude `node_modules`/`dist`.

Heuristic reminder: a hit means "look here". Intent decides.

---

## 1. Arrows on every button
**Why:** Every CTA gets `→` or an ArrowRight icon because the model equates "button" with "forward motion". Repetition drains the arrow of meaning and makes every action look identical.
**Detect:** `rg -n "→|&rarr;|ArrowRight|ArrowUpRight|arrow-right|MoveRight"`
**Fine when:** a single primary CTA, a "next" in a real stepper, or `↗` marking an external link.
**Fix:**
```diff
- <Button>Get started <ArrowRight className="ml-2 h-4 w-4" /></Button>
- <Button variant="outline">Learn more <ArrowRight className="ml-2 h-4 w-4" /></Button>
+ <Button>Get started</Button>
+ <Button variant="outline">Learn more</Button>
```
Remove the icon import if unused. Make buttons distinct through hierarchy (filled vs text link), not decoration.

## 2. Little dots between words
**Why:** `Fast · Secure · Scalable`, `Docs · Blog · Careers`, `5 min read · Design · 2025`. The middle dot is a lazy separator that adds noise and breaks on wrap.
**Detect:** `rg -n "·|•|&middot;|&bull;"`
**Fine when:** breadcrumb-like metadata where the list is genuinely inline and short; true bullet lists.
**Fix:** use layout.
```diff
- <p>Design · 5 min read · Dec 2025</p>
+ <p class="meta"><span>Design</span><span>5 min read</span><time>Dec 2025</time></p>
+ .meta { display:flex; flex-wrap:wrap; gap:.25rem 1rem; }
```
For footer links use a plain list with gap, not dot-joined text.

## 3. Overused eyebrows
**Why:** A tiny uppercase tracked label above every heading ("FEATURES", "HOW IT WORKS", "PRICING") restates the heading and creates a template rhythm: label, headline, subhead, repeat.
**Detect:** `rg -n "uppercase.*tracking-(wide|\[)|tracking-(wide|\[).*uppercase|eyebrow|kicker|overline"`
**Fine when:** it carries information the heading does not (category, date, status), used once or twice, not on every section.
**Fix:** delete the label; if it contained the real topic, fold it into the heading.
```diff
- <p class="text-xs uppercase tracking-widest text-muted">Features</p>
- <h2>Everything you need to ship</h2>
+ <h2>What it does</h2>
```

## 4. Cream backgrounds
**Why:** Warm off-white (`#FAF7F2`, `stone-50`, "paper", "cream") paired with a serif is the default "tasteful" look. It signals taste without any actual brand decision.
**Detect:** `rg -ni "#(faf7f2|f5f1e8|fbf8f3|faf9f6|f7f3ea|fdf8f0)|bg-(stone|amber|orange|yellow)-(50|100)|--(cream|parchment|ivory|paper)"`
**Fine when:** the brand genuinely owns warm paper tones (a bakery, a stationery or print brand) and the colour sits in the brand guide.
**Fix:** derive neutrals from the accent hue (very low chroma, same hue) or use true white/near-black. Define once:
```css
:root{
  --surface: oklch(99% 0.004 250);   /* cool-tinted white, hue from brand */
  --surface-2: oklch(96.5% 0.006 250);
  --ink: oklch(20% 0.02 250);
  --accent: oklch(52% 0.17 250);
}
```
Replace every hard-coded cream with `var(--surface)`.

## 5. One italic word in the headline
**Why:** "Build *faster* with confidence." An italic serif word inside a sans headline is the signature move of generated hero sections.
**Detect:** `rg -nU "<h[12][^>]*>(?s:.){0,400}?<(em|i)\b"` and `rg -n "h[12] em"`
**Fine when:** italic is semantically required (a book title, a foreign word) or the whole headline is set in italic by design.
**Fix:**
```diff
- <h1>Design systems that <em>actually</em> scale</h1>
+ <h1>Design systems that scale past ten teams</h1>
```
If you need emphasis, make the sentence itself carry it with a specific claim.

## 6. Sparkle icons
**Why:** ✨ / `Sparkles` icon marks anything "AI" or "magic" and has become the universal badge of generated UI.
**Detect:** `rg -ni "sparkle|✨|Wand2?\b"`
**Fine when:** the product literally is about sparkle/effects, or the icon is user-facing AI affordance your product defines (rare; be sure).
**Fix:** remove the icon. For an AI feature, label it with what it does ("Summarise thread") and use a neutral icon or none.
```diff
- <button><Sparkles className="h-4 w-4" /> AI Magic Generate</button>
+ <button>Draft release notes from commits</button>
```

## 7. Everything in a card
**Why:** Every block is `rounded-2xl border shadow p-6`. When everything is boxed, nothing is grouped; hierarchy flattens.
**Detect:** `rg -c "rounded-(xl|2xl|3xl)"` per file; scan flags 6+ lines with rounded + border/shadow. **Always confirm visually.**
**Fine when:** items are discrete objects: products, pricing plans, people, clickable items, dashboard widgets.
**Fix:** use whitespace, column structure, hairline rules and type scale.
```diff
- <div class="rounded-2xl border bg-white p-6 shadow-sm"><h3>Fast</h3><p>…</p></div>
+ <div class="border-t pt-6"><h3>Fast</h3><p>…</p></div>
```
Aim for cards on at most one section of the page.

## 8. The word "quiet"
**Why:** "Quiet confidence", "a quieter way to…", "quietly powerful". A signature vocabulary tic.
**Detect:** `rg -niw "quiet|quietly"`
**Fix:** say the specific thing. "Quietly powerful analytics" → "Dashboards that load in under a second." (Only if true.)

## 9. Numbered sections
**Why:** `01 / 02 / 03` labels on sections or features that have no sequence. They imply order and rigour that does not exist.
**Detect:** `rg -n ">\s*0[1-9]\s*<|padStart\(2|counter\("`
**Fine when:** actual steps (setup, process), or a numbered list editorial design requires.
**Fix:** remove the number. If order matters, use a real ordered list with meaningful step titles.
```diff
- <span>01</span><h3>Fast Imports</h3>
- <span>02</span><h3>Team Roles</h3>
+ <h3>CSV &amp; Parquet imports</h3>
+ <h3>Workspace permissions</h3>
```

## 10. Pulsing green dots
**Why:** A glowing/pulsing green dot next to "Available for work" or "All systems operational" is decorative fake liveness.
**Detect:** `rg -n "animate-(pulse|ping)|@keyframes (pulse|ping)|(live|status|online)-dot"`
**Fine when:** it reflects actual state from an API or status page, with a static fallback and reduced-motion support.
**Fix:** remove it, or bind it to real data:
```tsx
const { status } = useStatusPage();   // real source
<span aria-label={status.label} className={dot[status.level]} />   // no pulse
```

## 11. Blurry glows behind the hero
**Why:** Absolute-positioned blurred gradient blobs (`blur-3xl`, `filter: blur(120px)`) give an instant "premium" feel, which is why every generated landing page has one.
**Detect:** `rg -n "blur-(2xl|3xl)|blur-\[[4-9][0-9]|blur\((4[0-9]|[5-9][0-9]|[0-9]{3})px\)"`
**Fine when:** it is part of a documented brand gradient system and used sparingly.
**Fix:** delete the layer (and its wrapper). Replace with a flat surface, a real product screenshot, photography or a purposeful illustration. Check `overflow-hidden` wrappers that only existed to contain the glow.

## 12. Instrument Serif
**Why:** The font currently stamped on a huge share of generated heroes, especially paired with sans body and an italic word.
**Detect:** `rg -ni "instrument[ _-]?serif"`
**Fine when:** it was chosen by a designer for this brand.
**Fix:** choose a pairing for reasons (see `replacement-playbook.md`). Remove the font from `<link>`, `next/font`, `@import` and Tailwind config. Check fallbacks and headings weights.

## 13. Coloured left borders
**Why:** Callouts, quotes and cards with `border-l-4 border-indigo-500` are a default "emphasis" device.
**Detect:** `rg -n "border-l-[2-8]|border-left:\s*[2-8]px"`
**Fix:**
```diff
- <blockquote class="border-l-4 border-blue-500 pl-4">…</blockquote>
+ <blockquote class="text-xl leading-snug">…<footer class="mt-3 text-sm text-muted">Name, Role at Company</footer></blockquote>
```
For alerts use an icon + tinted background. For quotes use scale and whitespace.

## 14. Three icon cards in a row
**Why:** icon, bold title, two lines of text, ×3. The default "features" section. It says nothing specific.
**Detect:** `rg -n "grid-cols-3|repeat\(3"`; confirm visually that each cell has icon + title + blurb.
**Fine when:** you have exactly three parallel, concrete items and no better evidence of them.
**Fix (pick one):**
- A real product screenshot with 2-3 annotated captions.
- One featured capability large, others as a compact list.
- A comparison table or a before/after.
- A single sentence of copy per feature in a plain two-column definition list.
Do not simply change 3 columns to 4.

## 15. Pills above the headline
**Why:** "✨ Now in beta", "New: v2.0 is here" in a rounded pill above the `<h1>`.
**Detect:** the scan's multiline rule; `rg -nU "rounded-full[^>]*>[^<]{0,80}</(span|div)>\s*<h1"`
**Fine when:** an announcement is truly time-sensitive and links somewhere real.
**Fix:** delete. If there is a launch, put it in a slim announcement bar at the top of the page with a real link and an end date.
```diff
- <span class="rounded-full border px-3 py-1 text-xs">✨ Introducing v2.0</span>
  <h1>Invoice in any currency</h1>
```

## 16. The word "real"
**Why:** "Real results", "built for real teams", "real-world", "the real you". Filler implying competitors are fake.
**Detect:** `rg -niw "real" | rg -vi "real-time|real estate"`
**Fix:** delete the word and see if the sentence still works; if it needs it, say what is actually true.

## 17. Made-up stats
**Why:** "10,000+ teams", "99.9% uptime", "3x faster", "4.9★", testimonials from "Sarah Chen". Generators invent social proof. Shipping it is dishonest and can be legally risky.
**Detect:** the stats patterns in `scan.py`; also read stat rows, logo walls and testimonial cards by eye.
**Fix:** ask the owner for real figures and sources. Otherwise remove the section. If a placeholder must stay for staging, mark it visibly (`<!-- TODO(owner): real figure -->` and a build guard) and tell the user.
**Never** replace one invented number with another.

## 18. Two-word sentences
**Why:** "Fast. Simple. Yours." "Built different." "No fluff." Staccato fragments mimic confidence while saying nothing.
**Detect:** `rg -nU "([A-Z][a-z]+( [a-z]+)?\.\s+){2}[A-Z]"`
**Fix:** one sentence, one concrete claim. "Fast. Simple. Yours." → "Import your invoices from CSV in under a minute."

## 19. Sections fading on scroll
**Why:** Every section fades/slides up when it enters the viewport (`whileInView`, AOS, `opacity-0 translate-y-4`). It delays reading, breaks print/no-JS/crawlers, and adds nothing.
**Detect:** `rg -n "whileInView|data-aos|IntersectionObserver|useInView|opacity-0.*translate-y|fade-?in-?up|\.reveal"`
**Fine when:** one purposeful entrance that explains something (e.g. a chart drawing), with reduced-motion fallback.
**Fix:** remove the wrapper and the library. Content visible by default. If you keep any motion:
```css
@media (prefers-reduced-motion: reduce){ *{ animation:none !important; transition:none !important; } }
```

## 20. Dithering
**Why:** Dithered gradients, halftone, noise and grain overlays are used to fake "texture/craft".
**Detect:** `rg -ni "dither|halftone|bayer|feTurbulence|image-rendering:\s*pixelated|noise\.(png|svg)|film-grain"`
**Fine when:** the brand is a retro/pixel/print aesthetic and the effect is applied to real imagery with intent.
**Fix:** remove the effect or swap in real photography, illustration or product UI. Check page weight afterwards.

---

# Bonus tells

## B1. Gradient text and default indigo-violet
**Detect:** `rg -n "bg-clip-text.*text-transparent|from-(indigo|violet|purple)-|#6366f1|#8b5cf6"`
**Fix:** one solid accent colour; headline in ink colour. Gradients, if any, in a single brand hue range.

## B2. Glassmorphism overuse
**Detect:** `rg -n "backdrop-blur"`
**Fix:** use blur only for a sticky header over scrolling content. Elsewhere use a solid surface with a hairline border.

## B3. AI-voice vocabulary
elevate, seamless, unlock the power, leverage, effortless, supercharge, game-changing, revolutionise, next-generation, cutting-edge, delve, tapestry, reimagine, empower, "in today's fast-paced world", "take it to the next level", "crafted with care".
**Fix:** rewrite with plain verbs and specific facts. See `copywriting.md`.

## B4. Emoji as feature icons
🚀 ⚡ 🔒 🎯 💡 🔥 as bullet/feature icons.
**Fix:** one consistent icon set at one stroke weight, or no icons.

## B5. Default AI font pairings
Fraunces, Playfair Display, Space Grotesk, DM Serif Display. Not wrong, but common defaults. Confirm intent; otherwise see the playbook.

## B6. Infinite marquee / logo ticker
**Why:** Horizontally scrolling strips of logos or badges (`animate-marquee`, `react-fast-marquee`) distract reading, hurt motion-sensitive users, and often pad out thin social proof.
**Detect:** `rg -ni "animate-marquee|@keyframes\s+marquee|react-fast-marquee|marquee-track"`
**Fix:** remove the marquee animation. If you have 4–6 real customer logos with permission, render them in a quiet static row; otherwise omit.

## B7. Fake window chrome (traffic-light dots)
**Why:** Empty mock UI frames topped with red/yellow/green dots (`#ff5f56`, `#ffbd2e`, `#27c93f`) around placeholder rectangles look like template filler.
**Detect:** `rg -n "bg-red-[45]00.*bg-(yellow|amber)-[45]00.*bg-(green|emerald)-[45]00"`
**Fix:** replace with an actual cropped screenshot of the running product (`alt` text + dimensions) or a clean diagram of the workflow.

## B8. Animated stat counters
**Why:** Numbers spinning up from 0 (`CountUp`, `NumberTicker`) draw attention to figures that are frequently invented and delay reading the actual value.
**Detect:** `rg -n "CountUp|react-countup|NumberTicker|number-ticker|animateNumber"`
**Fix:** verify the number has a real source and date, then render it statically in tabular numerals (`font-variant-numeric: tabular-nums`).

---

# Beyond grep: layout-level tells (review by eye)

These have no reliable regex but make a page read as generated:
- **Centered stack:** every section is centered heading + subhead + grid, with identical vertical padding.
- **Symmetry everywhere:** no asymmetric, edge-aligned or dense-vs-sparse contrast.
- **Same radius, same shadow, same border** on everything.
- **Stock-feeling hero:** headline, subhead, two buttons (one filled, one outline), a mock UI that is a rounded rectangle with three dots.
- **Logo wall of fake brands**; **testimonial trio** with initials avatars.
- **Footer** with four columns of dead links.
- **FAQ accordion** with generic questions.
- **Copy that fits any product:** swap the product name and nothing changes.

Fixes for these live in the layout section of `replacement-playbook.md`.
