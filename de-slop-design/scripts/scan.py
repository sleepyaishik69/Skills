#!/usr/bin/env python3
"""
deslop scan - heuristic detector for "AI slop" design tells in front-end source.

Zero dependencies (Python 3.8+). Scans HTML/CSS/JS/TS/JSX/TSX/Vue/Svelte/Astro/MDX
and content files for the 20 classic tells of vibe-coded sites, plus a few bonus tells.

Usage:
    python3 scan.py [PATH ...] [options]

    python3 scan.py .                          # scan current project
    python3 scan.py src --format markdown      # report you can paste into a PR
    python3 scan.py . --format json > deslop.json
    python3 scan.py . --fail-on high           # CI gate (exit 1 on any high finding)
    python3 scan.py . --only 1,3,12 --max-per-rule 20
    python3 scan.py --list                     # print every sign and its fix

Suppressing intentional uses (keep these rare, and say why in a nearby comment):
    <!-- deslop-ignore 1 -->          ignore sign #1 on this line
    // deslop-ignore-next-line 12     ignore sign #12 on the next line
    /* deslop-ignore */               ignore every sign on this line

This is a HEURISTIC. Grep cannot judge layout, hierarchy, or intent. A hit means
"look here", not "this is wrong". Always read the page too (see SKILL.md).
"""
from __future__ import annotations

import argparse
import fnmatch
import json
import os
import re
import sys
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Set

VERSION = "1.1.0"

SEV_RANK = {"info": 0, "low": 1, "med": 2, "high": 3}
SEV_WEIGHT = {"info": 0, "low": 1, "med": 2, "high": 3}

EXT_KINDS: Dict[str, Set[str]] = {
    "markup": {".html", ".htm", ".jsx", ".tsx", ".vue", ".svelte", ".astro", ".mdx", ".md",
               ".njk", ".liquid", ".hbs", ".php", ".erb", ".twig", ".cshtml", ".razor"},
    "style": {".css", ".scss", ".sass", ".less", ".styl", ".pcss"},
    "script": {".js", ".mjs", ".cjs", ".ts"},
    "data": {".json", ".yaml", ".yml", ".toml"},
}
EXT_TO_KIND = {ext: kind for kind, exts in EXT_KINDS.items() for ext in exts}

ALL = frozenset(EXT_KINDS)
COPY = frozenset({"markup", "script", "data"})
MARKUP_ONLY = frozenset({"markup"})

SKIP_DIRS = {
    "node_modules", ".git", ".next", ".nuxt", ".svelte-kit", ".output", ".vercel", ".turbo",
    ".cache", "dist", "build", "out", "coverage", "vendor", "__pycache__", ".venv", "venv",
    ".parcel-cache", ".astro", "storybook-static",
}
SKIP_DATA_FILES = re.compile(
    r"(?:^|/)(?:package(?:-lock)?|tsconfig[\w.-]*|jsconfig[\w.-]*|composer|components|biome|"
    r"\.eslintrc[\w.-]*|\.prettierrc[\w.-]*|renovate|vercel|netlify|turbo)\.(?:json|toml)$"
    r"|(?:^|/)(?:pnpm-lock|yarn\.lock|bun\.lockb)",
    re.I,
)
MAX_BYTES = 1_500_000


# --------------------------------------------------------------------------- rules


@dataclass
class Pat:
    rx: "re.Pattern[str]"
    sev: Optional[str] = None
    msg: Optional[str] = None
    kinds: Optional[frozenset] = None
    multiline: bool = False


def P(rx, sev=None, msg=None, kinds=None, ml=False, flags=0) -> Pat:
    f = flags | (re.DOTALL if ml else 0)
    return Pat(re.compile(rx, f), sev, msg, frozenset(kinds) if kinds else None, ml)


@dataclass
class Rule:
    id: str
    name: str
    sev: str
    kinds: frozenset
    pats: List[Pat]
    fix: str
    threshold: int = 1  # minimum distinct hit-lines per file before reporting
    review: bool = False  # needs a human/visual check; grep alone cannot confirm
    bonus: bool = False


I = re.I

RULES: List[Rule] = [
    Rule("1", "Arrows on every button", "med", ALL, [
        P(r"\u2192|&rarr;|&#8594;|&#x2192;"),
        P(r"Arrow(?:Right|UpRight|Forward)|\barrow-(?:right|up-right)\b|\bMoveRight\b|\bIconArrow\w*"),
    ], "Keep an arrow only where it signals real direction or an external link (max one per view). Remove the rest.",
         threshold=3),

    Rule("2", "Little dots between words", "low", ALL, [
        P(r"&middot;|&bull;|&#183;|&#8226;|&#xb7;|\u00b7|\u2022"),
    ], "Replace dot separators with layout: gap, a real divider, or separate lines. Bullets only in true lists.",
         threshold=3),

    Rule("3", "Overused eyebrows", "med", ALL, [
        P(r"\buppercase\b.*\btracking-(?:wide|\[[^\]]*em\])"),
        P(r"\btracking-(?:wide|\[[^\]]*em\]).*\buppercase\b"),
        P(r"\b(?:eyebrow|kicker|overline|pretitle|section-label|section-tag)\b", flags=I),
        P(r"letter-spacing\s*:\s*0?\.(?:[1-9]\d*)em", sev="low", kinds={"style"},
          msg="wide letter-spacing (check if used on small uppercase labels)"),
    ], "Delete eyebrows from most sections. Keep at most one, and only if it carries information (category, date).",
         threshold=3),

    Rule("4", "Cream backgrounds", "med", ALL, [
        P(r"#(?:faf7f2|f5f1e8|fbf8f3|faf9f6|f7f3ea|f5f0e8|fdf8f0|faf5ee|f4efe6|f8f5ee|fefcf8|faf8f5|"
          r"f6f1e9|fbf7f0|f5f5dc|fffdd0|fffaf0|fdf6e3|f9f6f0|f7f4ec|faf6ef|f3eee5|efe9dd)\b", flags=I),
        P(r"(?:--|bg-|\.|#)(?:cream|parchment|ivory|ecru|paper|oat|linen)(?![\w-])", flags=I),
        P(r"\bbg-(?:stone|amber|orange|yellow)-(?:50|100)\b"),
    ], "Derive the neutral from the brand hue, or use true white / true dark. Define it once as a token."),

    Rule("5", "One italic word in the headline", "med", ALL, [
        P(r"<h[12]\b[^>]*>(?:(?!</h[12]>).){0,400}?<(?:em|i)\b[^>]*>[^<]{1,40}</(?:em|i)>", ml=True),
        P(r"<h[12]\b[^>]*>(?:(?!</h[12]>).){0,400}?<span\b[^>]*\bitalic\b", ml=True),
        P(r"\bh[12]\s+(?:em|i)\b", kinds={"style"}),
    ], "Set the headline in one style. Create emphasis through the sentence itself, or size/weight of the whole line."),

    Rule("6", "Sparkle icons", "med", ALL, [
        P(r"\bSparkles?\b|Sparkle[A-Z]\w*|\u2728|\bWand2?\b|lucide-sparkles", flags=I),
    ], "Remove. Use no icon, or an icon that depicts the real feature."),

    Rule("7", "Everything in a card", "low", MARKUP_ONLY, [
        P(r"^(?=.*\brounded-(?:xl|2xl|3xl)\b)(?=.*(?:\bborder\b|\bshadow\b))"),
    ], "Cards only for discrete, comparable or clickable objects. Use whitespace, rules and columns for the rest.",
         threshold=6, review=True),

    Rule("8", 'The word "quiet"', "med", COPY, [
        P(r"(?<![-\w])quiet(?:ly)?\b", flags=I),
    ], "Rewrite the line with a specific, concrete claim."),

    Rule("9", "Numbered sections", "med", ALL, [
        P(r">\s*0[1-9]\s*<"),
        P(r"padStart\(\s*2\s*,\s*['\"]0['\"]\s*\)"),
        P(r"\b(?:num|number|step|index|n)\s*:\s*['\"]0[1-9]['\"]"),
        P(r"content\s*:\s*counter\(", kinds={"style"}),
    ], "Remove numbering unless the order genuinely matters (real steps).", threshold=2),

    Rule("10", "Pulsing green dots", "med", ALL, [
        P(r"^(?=.*(?:green|emerald|lime)-[3-6]00)(?=.*animate-(?:pulse|ping))", sev="high",
          msg="pulsing green dot (fake live status?)"),
        P(r"animate-(?:pulse|ping)"),
        P(r"@keyframes\s+(?:pulse|ping|blink|breathe)\b"),
        P(r"animation(?:-name)?\s*:[^;]*\b(?:pulse|ping)\b"),
        P(r"\b(?:live|status|pulse|online)-dot\b", flags=I),
    ], "Remove fake 'live/online/available' indicators. Keep only if wired to real state."),

    Rule("11", "Blurry glows behind the hero", "med", ALL, [
        P(r"\bblur-(?:2xl|3xl)\b", sev="high"),
        P(r"\bblur-\[(?:[4-9]\d|\d{3,})px\]", sev="high"),
        P(r"blur\(\s*(?:[4-9]\d|\d{3,})px\s*\)", sev="high"),
        P(r"(?:\.|#|--|class(?:Name)?=[\"'{`][^\"'`]*\b)[\w-]*(?:glow|aurora|blob|orb)\b", sev="low", flags=I,
          msg="decorative glow/blob naming"),
    ], "Delete the glow. Use a flat colour, a real image or screenshot, or a deliberate graphic."),

    Rule("12", "Instrument Serif", "high", ALL, [
        P(r"instrument[\s_+-]?serif", flags=I),
    ], "Pick a type pairing on purpose (see references/replacement-playbook.md). Check sibling defaults too."),

    Rule("13", "Coloured left borders", "med", ALL, [
        P(r"\bborder-l-[2-8]\b|\bborder-l-\[[2-8]px\]"),
        P(r"border-left\s*:\s*[2-8]px\s+solid|border-inline-start\s*:\s*[2-8]px"),
    ], "Remove. Use a tinted background, an icon, or typographic emphasis for callouts and quotes."),

    Rule("14", "Three icon cards in a row", "low", MARKUP_ONLY | frozenset({"style"}), [
        P(r"\bgrid-cols-3\b", sev="low", msg="3-column grid: verify visually (icon-card trio?)"),
        P(r"grid-template-columns\s*:\s*repeat\(\s*3\s*,", sev="low", msg="3-column grid: verify visually"),
        P(r"grid-cols-3\b(?:(?!</section>).){0,2500}?(?:<svg|<Icon|lucide|<img|[\U0001F300-\U0001FAFF])",
          sev="med", ml=True, kinds={"markup"}, msg="3-column grid containing icons: likely icon-card trio"),
    ], "Restructure: real product screenshot with captions, a list with varied weight, or one featured item plus text.",
         review=True),

    Rule("15", "Pills above the headline", "med", COPY | frozenset({"style"}), [
        P(r"<(?:span|div|p|a|Badge)\b[^>]*\brounded-full\b[^>]*>[^<]{0,80}"
          r"(?:</?[a-zA-Z][^>]*>[^<]{0,80}){0,4}</(?:span|div|p|a|Badge)>(?:\s*</(?:div|p)>)?\s*<h1\b",
          sev="high", ml=True, kinds={"markup"}, msg="pill/badge directly above <h1>"),
        P(r">\s*(?:\u2728\s*)?(?:now in beta|introducing\b|just launched|now live|announcing\b|"
          r"new\s*[:\u2014-]|v\d+(?:\.\d+)+ is (?:here|live))[^<]{0,60}<", flags=I,
          msg="announcement-pill copy"),
    ], "Delete the pill. Let the headline carry the message."),

    Rule("16", 'The word "real"', "low", COPY, [
        P(r"\breal\b(?![- ](?:time|estate))", flags=I, kinds={"markup", "data"}),
    ], "Rewrite with the actual specific benefit, or cut the word."),

    Rule("17", "Made-up stats", "high", COPY, [
        P(r"\b\d{1,3}(?:,\d{3})+\+?\s*(?:\+|users|customers|teams|developers|companies|downloads|businesses)\b",
          flags=I),
        P(r"\b99\.9+%"),
        P(r"\b\d{1,3}(?:\.\d)?[xX]\s+(?:faster|more|better|growth|productivity|roi)\b", flags=I),
        P(r"\b\d+(?:\.\d+)?[kKmM]\+"),
        P(r"\b(?:trusted|loved|used|chosen)\s+by\b[^<\n]{0,40}\d", flags=I),
        P(r"\b4\.[89]\s*(?:/\s*5|\u2605|stars?)", flags=I),
        P(r"\b\d{2,3}%\s+(?:of|increase|faster|reduction|improvement|satisfaction)\b", flags=I),
        P(r"\b\d+\+?\s+(?:happy\s+)?(?:customers|clients|users|teams)\b", flags=I),
        P(r"\b(?:Sarah Chen|Alex Rivera|Marcus Johnson|Emily Rodriguez|Michael Chen|David Kim|"
          r"Jane Cooper|John Doe|Jane Doe)\b", sev="med", msg="placeholder person name (fake testimonial?)"),
        P(r"\bAcme(?:\s+(?:Corp|Inc|Co))?\b|lorem ipsum", sev="med", flags=I,
          msg="placeholder company/text"),
    ], "NEVER invent numbers. Replace with real data from the owner, or remove the section. Mark TODOs visibly."),

    Rule("18", "Two-word sentences", "med", COPY, [
        P(r"(?:\b[A-Z][a-z']{1,14}(?: [a-z']{1,14})?\.\s+){2}[A-Z][a-z']{1,14}(?: [a-z']{1,14})?\.",
          ml=True, msg="three consecutive 1-2 word sentences"),
        P(r"\b[A-Z][a-z]{2,12}\.\s+[A-Z][a-z]{2,12}\.(?=\s|<|$)", sev="low", ml=True,
          msg="two consecutive one-word sentences"),
    ], "Write one plain sentence stating a concrete fact about the product."),

    Rule("19", "Sections fading on scroll", "med", ALL, [
        P(r"whileInView|data-aos|\bAOS\.init|useInView|ScrollReveal|ScrollTrigger", sev="high"),
        P(r"IntersectionObserver|animate-on-scroll|scroll-?reveal|reveal-on-scroll|fade-?in-?up|fadeInUp",
          flags=I),
        P(r"class(?:Name)?=[\"'{`][^\"'`]*\breveal\b|\.reveal\b"),
        P(r"opacity-0[^\"'`\n]*translate-y|translate-y-\d+[^\"'`\n]*opacity-0"),
    ], "Remove scroll-reveal. Content must be visible without JS; honour prefers-reduced-motion for any motion."),

    Rule("20", "Dithering", "med", ALL, [
        P(r"\bdither(?:ing|ed)?\b|halftone|\bbayer\b|feTurbulence", flags=I),
        P(r"image-rendering\s*:\s*(?:pixelated|crisp-edges)"),
        P(r"\bnoise\.(?:png|svg|webp|jpg)\b|\bfilm-grain\b", flags=I),
        P(r"\bgrain(?:y)?\b", sev="low", flags=I, msg="grain texture (check if decorative)"),
    ], "Remove the effect or replace it with real imagery. Texture needs a reason."),

    # ------------------------------------------------------------------ bonus tells
    Rule("B1", "Gradient text / default indigo-violet", "med", ALL, [
        P(r"\bbg-clip-text\b.*\btext-transparent\b|\btext-transparent\b.*\bbg-clip-text\b"),
        P(r"-webkit-background-clip\s*:\s*text"),
        P(r"\bfrom-(?:indigo|violet|purple|fuchsia|pink)-\d{3}\b"),
        P(r"#(?:6366f1|8b5cf6|a855f7|7c3aed|4f46e5)\b", flags=I),
    ], "Use one solid accent from the brand. Drop gradient text and the default indigo-to-violet wash.", bonus=True),

    Rule("B2", "Glassmorphism overuse", "low", ALL, [
        P(r"\bbackdrop-blur(?:-\w+)?\b|backdrop-filter\s*:\s*blur"),
    ], "Use backdrop blur only where content scrolls beneath a sticky bar. Otherwise use solid surfaces.",
         threshold=3, bonus=True),

    Rule("B3", "AI-voice vocabulary", "low", frozenset({"markup", "data"}), [
        P(r"\b(?:elevate[sd]?|seamless(?:ly)?|leverag(?:e|es|ing)|effortless(?:ly)?|supercharge[sd]?|"
          r"game-?chang(?:er|ing)|revolutioni[sz]e[sd]?|next-?gen(?:eration)?|cutting-?edge|"
          r"state-of-the-art|delve|tapestry|reimagin(?:e|ed|ing)|empower(?:s|ing)?|"
          r"unlock(?:s|ed)?\s+(?:the\s+)?(?:power|potential)|in today'?s (?:fast-paced|digital)|"
          r"take[s]?\s+(?:it|your \w+)\s+to the next level|crafted with (?:care|love))\b", flags=I),
    ], "Rewrite in plain, specific language. See references/copywriting.md.", bonus=True),

    Rule("B4", "Emoji as feature icons", "low", MARKUP_ONLY, [
        P(r"(?:\U0001F680|\u26A1|\U0001F512|\U0001F3AF|\U0001F4A1|\U0001F525|\U0001F916|\U0001F9E0|"
          r"\U0001F4C8|\U0001F6E1|\u2B50)"),
    ], "Replace emoji with real icons from one consistent set, or remove.", threshold=3, bonus=True),

    Rule("B5", "Default AI font pairings", "info", ALL, [
        P(r"\b(?:Fraunces|Playfair[\s_+]Display|Space[\s_+]Grotesk|DM[\s_+]Serif(?:[\s_+]Display)?)\b", flags=I),
    ], "Not wrong by themselves, but they are what generators reach for. Confirm the choice was deliberate.",
         bonus=True),

    Rule("B6", "Infinite marquee / logo ticker", "med", ALL, [
        P(r"\banimate-marquee\b|@keyframes\s+marquee\b|\breact-fast-marquee\b|\bmarquee-(?:track|strip|wrapper|content)\b", flags=I),
    ], "Replace scrolling logo strips with static, real customer proof (with permission) or omit.",
         bonus=True),

    Rule("B7", "Fake window chrome (traffic-light dots)", "low", MARKUP_ONLY, [
        P(r"bg-red-[45]00(?:(?!</div).){0,220}?bg-(?:yellow|amber)-[45]00(?:(?!</div).){0,220}?bg-(?:green|emerald)-[45]00",
          ml=True, msg="three traffic-light dots (fake UI mockup?)"),
        P(r"#ff5f5[67](?:(?!</svg|</div).){0,220}?#ffbd2e(?:(?!</svg|</div).){0,220}?#27c93f",
          ml=True, flags=I, msg="macOS traffic-light dots in mockup"),
    ], "Replace decorative window mockups with a real product screenshot or a focused diagram.",
         bonus=True),

    Rule("B8", "Animated stat counters", "med", ALL, [
        P(r"\b(?:react-countup|CountUp|NumberTicker|number-ticker|animateNumber)\b"),
    ], "Verify the underlying number is real and sourced. Static, clearly sourced numbers build more trust than spinning counters.",
         bonus=True),
]

RULE_ORDER = {r.id: i for i, r in enumerate(RULES)}
RULE_BY_ID = {r.id: r for r in RULES}


# --------------------------------------------------------------------------- scanning


@dataclass
class Finding:
    rule_id: str
    name: str
    sev: str
    path: str
    line: int
    snippet: str
    msg: str = ""


IGN_RX = re.compile(r"deslop-ignore(-next-line)?\b[:\s]*([A-Za-z0-9,\s]*)")
ID_TOKEN = re.compile(r"B?\d{1,2}", re.I)


def parse_ignores(lines: List[str]) -> Dict[int, Optional[Set[str]]]:
    """line number -> None (ignore all) or set of rule ids."""
    out: Dict[int, Optional[Set[str]]] = {}
    for i, line in enumerate(lines, 1):
        m = IGN_RX.search(line)
        if not m:
            continue
        target = i + 1 if m.group(1) else i
        ids = {t.upper() for t in re.split(r"[,\s]+", m.group(2).strip()) if t and ID_TOKEN.fullmatch(t)}
        if not ids:
            out[target] = None
        elif target in out and out[target] is None:
            continue
        else:
            out.setdefault(target, set()).update(ids)  # type: ignore[union-attr]
    return out


def iter_files(paths: List[str], excludes: List[str]):
    def excluded(p: str) -> bool:
        parts = p.replace("\\", "/").split("/")
        return any(fnmatch.fnmatch(p, pat) or pat in parts for pat in excludes)

    for base in paths:
        if os.path.isfile(base):
            yield base
            continue
        for root, dirs, files in os.walk(base):
            dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not excluded(os.path.join(root, d)))
            for f in sorted(files):
                p = os.path.join(root, f)
                if not excluded(p):
                    yield p


def classify(path: str) -> Optional[str]:
    low = path.lower()
    if low.endswith((".min.js", ".min.css", ".map", ".d.ts")):
        return None
    kind = EXT_TO_KIND.get(os.path.splitext(low)[1])
    if kind == "data" and SKIP_DATA_FILES.search(low.replace("\\", "/")):
        return None
    return kind


def scan_file(path: str, kind: str, active: List[Rule]) -> List[Finding]:
    try:
        if os.path.getsize(path) > MAX_BYTES:
            return []
        with open(path, "r", encoding="utf-8", errors="replace") as fh:
            text = fh.read()
    except OSError:
        return []
    lines = text.splitlines()
    ign = parse_ignores(lines)
    results: List[Finding] = []

    for rule in active:
        if kind not in rule.kinds:
            continue
        hits: Dict[int, Finding] = {}
        for pat in rule.pats:
            if pat.kinds and kind not in pat.kinds:
                continue
            sev = pat.sev or rule.sev
            found = []
            if pat.multiline:
                for m in pat.rx.finditer(text):
                    found.append((text.count("\n", 0, m.start()) + 1, m))
            else:
                for i, line in enumerate(lines, 1):
                    if len(line) > 3000:
                        line = line[:3000]
                    m = pat.rx.search(line)
                    if m:
                        found.append((i, m))
            for ln, _m in found:
                ig = ign.get(ln, "absent")
                if ig is None or (isinstance(ig, set) and rule.id in ig):
                    continue
                snippet = lines[ln - 1].strip()[:140] if 0 < ln <= len(lines) else ""
                prev = hits.get(ln)
                if prev is None or SEV_RANK[sev] > SEV_RANK[prev.sev]:
                    hits[ln] = Finding(rule.id, rule.name, sev, path, ln, snippet, pat.msg or "")
        if len(hits) >= rule.threshold:
            results.extend(hits.values())
    return results


# --------------------------------------------------------------------------- reporting


def summarize(findings: List[Finding], files_scanned: int):
    by_rule: Dict[str, List[Finding]] = {}
    for f in findings:
        by_rule.setdefault(f.rule_id, []).append(f)
    core = {rid for rid in by_rule if not RULE_BY_ID[rid].bonus}
    score = sum(SEV_WEIGHT[f.sev] for f in findings)
    n = len(core)
    verdict = ("Clean" if n <= 1 else "Light" if n <= 4 else "Moderate" if n <= 9
               else "Heavy" if n <= 14 else "Severe")
    return by_rule, {
        "files_scanned": files_scanned,
        "findings": len(findings),
        "signs_triggered": n,
        "signs_total": sum(1 for r in RULES if not r.bonus),
        "bonus_triggered": len([rid for rid in by_rule if RULE_BY_ID[rid].bonus]),
        "score": score,
        "verdict": verdict,
    }


def top_sev(fs: List[Finding]) -> str:
    return max((f.sev for f in fs), key=lambda s: SEV_RANK[s])


def sorted_rules(by_rule):
    return sorted(by_rule, key=lambda rid: (-SEV_RANK[top_sev(by_rule[rid])], RULE_ORDER[rid]))


def label(rid: str) -> str:
    return f"#{rid}" if rid.isdigit() else rid


def render_text(findings, files_scanned, max_per, color):
    by_rule, s = summarize(findings, files_scanned)
    c = (lambda code, t: f"\033[{code}m{t}\033[0m") if color else (lambda code, t: t)
    sev_col = {"high": "31;1", "med": "33;1", "low": "36", "info": "2"}
    out = [c("1", f"DE-SLOP SCAN v{VERSION}"),
           f"{s['files_scanned']} files scanned | {s['findings']} findings | "
           f"{s['signs_triggered']}/{s['signs_total']} core signs triggered "
           f"(+{s['bonus_triggered']} bonus) | verdict: {c('1', s['verdict'])} | score {s['score']}", ""]
    if not findings:
        out.append("No tells detected. Still read the page by eye: grep cannot judge layout.")
    for rid in sorted_rules(by_rule):
        fs = sorted(by_rule[rid], key=lambda f: (f.path, f.line))
        rule = RULE_BY_ID[rid]
        sev = top_sev(fs)
        tag = c(sev_col[sev], f"[{sev.upper():4}]")
        rv = " (needs visual check)" if rule.review else ""
        out.append(f"{tag} {label(rid)} {rule.name}  x{len(fs)}{rv}")
        for f in fs[:max_per]:
            note = f"  <{f.msg}>" if f.msg else ""
            out.append(f"       {f.path}:{f.line}  {f.snippet}{note}")
        if len(fs) > max_per:
            out.append(f"       ... +{len(fs) - max_per} more (use --max-per-rule or --format json)")
        out.append(f"       fix: {rule.fix}")
        out.append("")
    return "\n".join(out)


def render_markdown(findings, files_scanned, max_per):
    by_rule, s = summarize(findings, files_scanned)
    out = ["# De-Slop Audit", "",
           f"**Verdict:** {s['verdict']} | **Signs triggered:** {s['signs_triggered']}/{s['signs_total']} "
           f"(+{s['bonus_triggered']} bonus) | **Findings:** {s['findings']} | **Files scanned:** "
           f"{s['files_scanned']} | **Score:** {s['score']}", ""]
    if not findings:
        out.append("No automated tells detected. Complete the visual review before signing off.")
        return "\n".join(out)
    out += ["| Sign | Severity | Hits | Planned fix |", "|---|---|---|---|"]
    for rid in sorted_rules(by_rule):
        rule = RULE_BY_ID[rid]
        out.append(f"| {label(rid)} {rule.name} | {top_sev(by_rule[rid])} | {len(by_rule[rid])} | {rule.fix} |")
    out += ["", "## Locations", ""]
    for rid in sorted_rules(by_rule):
        fs = sorted(by_rule[rid], key=lambda f: (f.path, f.line))
        out.append(f"### {label(rid)} {RULE_BY_ID[rid].name}")
        for f in fs[:max_per]:
            out.append(f"- `{f.path}:{f.line}` `{f.snippet.replace('`', chr(39))}`")
        if len(fs) > max_per:
            out.append(f"- ... +{len(fs) - max_per} more")
        out.append("")
    return "\n".join(out)


def render_json(findings, files_scanned):
    by_rule, s = summarize(findings, files_scanned)
    return json.dumps({
        "version": VERSION,
        "summary": s,
        "signs": [{
            "id": rid,
            "name": RULE_BY_ID[rid].name,
            "bonus": RULE_BY_ID[rid].bonus,
            "severity": top_sev(by_rule[rid]),
            "needs_visual_check": RULE_BY_ID[rid].review,
            "count": len(by_rule[rid]),
            "fix": RULE_BY_ID[rid].fix,
            "findings": [{"path": f.path, "line": f.line, "severity": f.sev, "snippet": f.snippet,
                          "note": f.msg} for f in sorted(by_rule[rid], key=lambda f: (f.path, f.line))],
        } for rid in sorted_rules(by_rule)],
    }, indent=2)


def render_sarif(findings):
    sarif_level = {"high": "error", "med": "warning", "low": "note", "info": "note"}
    used_ids = sorted({f.rule_id for f in findings}, key=lambda rid: RULE_ORDER[rid])
    rules = [{
        "id": f"DESLOP-{rid}",
        "name": RULE_BY_ID[rid].name,
        "shortDescription": {"text": f"{label(rid)} {RULE_BY_ID[rid].name}"},
        "fullDescription": {"text": RULE_BY_ID[rid].fix},
        "defaultConfiguration": {"level": sarif_level[RULE_BY_ID[rid].sev]},
    } for rid in used_ids]
    results = [{
        "ruleId": f"DESLOP-{f.rule_id}",
        "level": sarif_level[f.sev],
        "message": {"text": f"{f.name}: {f.msg}. Fix: {RULE_BY_ID[f.rule_id].fix}" if f.msg
                    else f"{f.name}. Fix: {RULE_BY_ID[f.rule_id].fix}"},
        "locations": [{
            "physicalLocation": {
                "artifactLocation": {"uri": f.path.replace("\\", "/").lstrip("./")},
                "region": {"startLine": f.line},
            }
        }],
    } for f in sorted(findings, key=lambda x: (x.path, x.line, RULE_ORDER[x.rule_id]))]
    return json.dumps({
        "$schema": "https://json.schemastore.org/sarif-2.1.0.json",
        "version": "2.1.0",
        "runs": [{
            "tool": {
                "driver": {
                    "name": "de-slop-design",
                    "version": VERSION,
                    "rules": rules,
                }
            },
            "results": results,
        }],
    }, indent=2)


def list_signs():
    for r in RULES:
        print(f"{label(r.id):>4}  [{r.sev:4}] {r.name}\n       fix: {r.fix}")


# --------------------------------------------------------------------------- main


def parse_ids(value: Optional[str]) -> Set[str]:
    return {t.strip().upper().lstrip("#") for t in (value or "").split(",") if t.strip()}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Detect AI-slop design tells in front-end source.")
    ap.add_argument("paths", nargs="*", default=["."], help="files or directories (default: .)")
    ap.add_argument("--format", choices=["text", "json", "markdown", "sarif"], default="text")
    ap.add_argument("--min-severity", choices=list(SEV_RANK), default="low",
                    help="hide findings below this severity (default: low; use info to include fonts note)")
    ap.add_argument("--only", help="comma-separated sign ids to run, e.g. 1,3,B2")
    ap.add_argument("--skip", help="comma-separated sign ids to skip")
    ap.add_argument("--no-bonus", action="store_true", help="skip bonus (B*) tells")
    ap.add_argument("--exclude", action="append", default=[], help="dir name or glob to exclude (repeatable)")
    ap.add_argument("--max-per-rule", type=int, default=8, help="locations shown per sign (text/markdown)")
    ap.add_argument("--fail-on", choices=["high", "med", "low", "none"], default="none",
                    help="exit 1 if any finding at or above this severity")
    ap.add_argument("--list", action="store_true", help="list all signs and fixes, then exit")
    ap.add_argument("--version", action="version", version=VERSION)
    args = ap.parse_args(argv)

    if args.list:
        list_signs()
        return 0

    only, skip = parse_ids(args.only), parse_ids(args.skip)
    active = [r for r in RULES
              if (not only or r.id in only) and r.id not in skip and not (args.no_bonus and r.bonus)]

    for p in args.paths:
        if not os.path.exists(p):
            print(f"error: path not found: {p}", file=sys.stderr)
            return 2

    findings: List[Finding] = []
    files = 0
    for path in iter_files(args.paths, args.exclude):
        kind = classify(path)
        if not kind:
            continue
        files += 1
        findings.extend(scan_file(path, kind, active))

    floor = SEV_RANK[args.min_severity]
    findings = [f for f in findings if SEV_RANK[f.sev] >= floor]

    if args.format == "json":
        print(render_json(findings, files))
    elif args.format == "markdown":
        print(render_markdown(findings, files, args.max_per_rule))
    elif args.format == "sarif":
        print(render_sarif(findings))
    else:
        use_color = sys.stdout.isatty() and not os.environ.get("NO_COLOR")
        print(render_text(findings, files, args.max_per_rule, use_color))

    if args.fail_on != "none":
        gate = SEV_RANK[args.fail_on]
        if any(SEV_RANK[f.sev] >= gate for f in findings):
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
