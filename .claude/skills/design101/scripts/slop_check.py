#!/usr/bin/env python3
"""slop_check.py: scan built UI code for AI-slop tells and for the Design 101 hard rules.

Usage:
    python3 slop_check.py <file-or-dir> [more paths] [--strict] [--json]

It scans .html .htm .css .scss .js .jsx .ts .tsx .vue .svelte .astro .swift .dart .kt
and skips node_modules, dist, build, .next, .git, vendor and minified files.

Exit code: 1 if any ERROR (or any WARN with --strict), otherwise 0.

To accept a deliberate exception, add `slop-ok: <reason>` in a comment on the same
line (for example a real Instagram logo color).
"""
from __future__ import annotations

import html
import json
import math
import os
import re
import sys
from dataclasses import dataclass, asdict
from html.parser import HTMLParser

EXTS = {".html", ".htm", ".css", ".scss", ".sass", ".less", ".js", ".jsx", ".ts", ".tsx", ".mjs",
        ".vue", ".svelte", ".astro", ".swift", ".dart", ".kt"}
SKIP_DIRS = {"node_modules", "dist", "build", ".next", ".git", "vendor", ".svelte-kit", ".output",
             "coverage", "target", ".turbo", ".cache"}
SKIP_FILES = {"squircle.js", "squircle.css", "slop_check.py"}
MARKUP = {".html", ".htm", ".vue", ".svelte", ".astro", ".jsx", ".tsx"}
STYLE = {".css", ".scss", ".sass", ".less"}


@dataclass
class Hit:
    severity: str  # ERROR | WARN
    rule: str
    file: str
    line: int
    snippet: str
    fix: str


# ----------------------------------------------------------------------------- color math
def _srgb_to_oklch(r: float, g: float, b: float):
    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = lin(r), lin(g), lin(b)
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l, m, s = (max(x, 0) ** (1 / 3) for x in (l, m, s))
    L = 0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s
    a = 1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s
    bb = 0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s
    return L, math.hypot(a, bb), math.degrees(math.atan2(bb, a)) % 360


def _hsl_to_rgb(h, s, l):
    c = (1 - abs(2 * l - 1)) * s
    x = c * (1 - abs((h / 60) % 2 - 1))
    m = l - c / 2
    seg = int(h // 60) % 6
    r, g, b = [(c, x, 0), (x, c, 0), (0, c, x), (0, x, c), (x, 0, c), (c, 0, x)][seg]
    return r + m, g + m, b + m


def banned_hue(L: float, C: float, H: float) -> bool:
    """Purple, violet, indigo, magenta, pink. Very dark navies and near-whites are exempt."""
    if C < 0.05 or L < 0.25 or L > 0.975:
        return False
    return H >= 272 or H < 10


HEX_RE = re.compile(r"#([0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b")
RGB_RE = re.compile(r"rgba?\(\s*([\d.]+)%?[\s,]+([\d.]+)%?[\s,]+([\d.]+)%?")
HSL_RE = re.compile(r"hsla?\(\s*([\d.]+)(?:deg)?[\s,]+([\d.]+)%[\s,]+([\d.]+)%")
OKLCH_RE = re.compile(r"oklch\(\s*([\d.]+)(%?)\s+([\d.]+)\s+([\d.]+)")


def colors_in(line: str):
    for m in HEX_RE.finditer(line):
        h = m.group(1)
        if len(h) in (3, 4):
            h = "".join(ch * 2 for ch in h[:3])
        h = h[:6]
        try:
            r, g, b = (int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))
        except ValueError:
            continue
        yield m.group(0), _srgb_to_oklch(r, g, b)
    for m in RGB_RE.finditer(line):
        r, g, b = (float(x) / 255 for x in m.groups())
        if max(r, g, b) <= 1:
            yield m.group(0), _srgb_to_oklch(r, g, b)
    for m in HSL_RE.finditer(line):
        h, s, l = float(m.group(1)), float(m.group(2)) / 100, float(m.group(3)) / 100
        yield m.group(0), _srgb_to_oklch(*_hsl_to_rgb(h % 360, s, l))
    for m in OKLCH_RE.finditer(line):
        L = float(m.group(1)) / (100 if m.group(2) else 1)
        yield m.group(0), (L, float(m.group(3)), float(m.group(4)))


# ----------------------------------------------------------------------------- word lists
BANNED_WORDS = [
    "unlock", "unleash", "elevate", "empower", "supercharge", "turbocharge", "revolutionize",
    "revolutionary", "reimagine", "reimagined", "redefine", "harness", "streamline", "skyrocket",
    "level up", "next level", "future-proof", "democratize", "seamless", "seamlessly", "effortless",
    "effortlessly", "cutting-edge", "cutting edge", "state-of-the-art", "next-gen", "next-generation",
    "game-changing", "game changer", "game-changer", "world-class", "best-in-class", "enterprise-grade",
    "blazing-fast", "blazing fast", "lightning-fast", "lightning fast", "unparalleled", "unprecedented",
    "synergy", "paradigm", "delve", "tapestry", "testament", "embark", "ever-evolving",
    "evolving landscape", "deep dive", "actionable insights", "valuable insights", "all-in-one",
    "one-stop", "magical", "innovative", "leverage", "leveraging", "intuitive", "robust", "comprehensive",
    "holistic", "realm", "foster", "fostering", "underscore", "underscores", "bolster", "garner", "resonate",
    "resonates", "delightful", "ignite", "powerful", "supercharged", "empowering", "elevating",
]
BANNED_PHRASES = [
    r"unlock the power", r"harness the power", r"not just an? \w+", r"more than just",
    r"built (?:for|by) (\w+),? (?:by|for) \1", r"everything you need to", r"all in one place",
    r"in today'?s (?:fast[- ]paced|digital)", r"in an era of", r"take your \w+ to the next level",
    r"ready to get started", r"ready to transform", r"join thousands", r"trusted by leading",
    r"loved by teams", r"say goodbye to", r"work smarter,? not harder", r"designed with you in mind",
    r"we'?re on a mission", r"the future of \w+ is here", r"whether you'?re an? ",
    r"stop \w+(?:ing)?\. start", r"\w+, reimagined", r"made simple",
]
PLACEHOLDERS = [
    r"lorem ipsum", r"\blorem\b", r"john doe", r"jane doe", r"jane smith", r"john smith",
    r"sarah chen", r"alex rivera", r"marcus chen", r"elena vasquez", r"\bacme\b", r"\bglobex\b",
    r"\binitech\b", r"\btechcorp\b", r"company inc", r"yourbrand", r"example\.com", r"\(555\)",
    r"123 main st", r"\$45,231\.89", r"\+20\.1% from last month", r"pravatar\.cc", r"randomuser\.me",
    r"ui-avatars\.com", r"\[insert ", r"utm_source=chatgpt",
]
GENERIC_CTAS = {"get started", "learn more", "click here", "submit", "sign up now", "start free trial",
                "ok", "read more"}
BANNED_FONTS_HARD = ["space grotesk", "syne", "clash display", "cabinet grotesk", "outfit"]
DEFAULT_FONTS = ["inter", "roboto", "arial", "open sans", "lato", "montserrat", "poppins",
                 "helvetica", "sans-serif"]
TW_BANNED = re.compile(
    r"\b(?:[a-z]+:)*(?:bg|text|from|via|to|ring|border|fill|stroke|shadow|outline|decoration|accent|caret|divide|placeholder)"
    r"-(?:indigo|violet|purple|fuchsia|pink|rose)-\d{2,3}\b")
TW_ROUNDED = re.compile(r"\brounded(?:-[tblrsexy]{1,2})?-(?:sm|md|lg|xl|2xl|3xl|\[[^\]]+\])(?=[\s\"'`}])")
EMOJI_RE = re.compile(
    "[\U0001F300-\U0001FAFF\U0001F1E6-\U0001F1FF\U0001F000-\U0001F2FF☀-⛿✀-➿"
    "⭐⭕⬛⬜⤴⤵〰〽㊗㊙️]")
EMOJI_SOFT = set("✓✔✕✖✗★☆→←↑↓↗↘")


# ----------------------------------------------------------------------------- html text extraction
class TextExtractor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip = 0
        self.stack: list[str] = []
        self.chunks: list[tuple[int, str, str]] = []  # (line, tag-context, text)
        self.has_title = False
        self.has_desc = False

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "svg", "code", "pre"):
            self.skip += 1
        self.stack.append(tag)
        if tag == "title":
            self.has_title = True
        if tag == "meta" and dict(attrs).get("name", "").lower() == "description":
            self.has_desc = True

    def handle_endtag(self, tag):
        if tag in ("script", "style", "svg", "code", "pre"):
            self.skip = max(0, self.skip - 1)
        if tag in self.stack:
            while self.stack and self.stack.pop() != tag:
                pass

    def handle_data(self, data):
        if self.skip or not data.strip():
            return
        ctx = next((t for t in reversed(self.stack) if t in ("h1", "h2", "h3", "button", "a")), "")
        self.chunks.append((self.getpos()[0], ctx, data))


# ----------------------------------------------------------------------------- scanning
def scan_file(path: str, project_flags: dict) -> list[Hit]:
    hits: list[Hit] = []
    ext = os.path.splitext(path)[1].lower()
    try:
        src = open(path, encoding="utf-8", errors="replace").read()
    except OSError:
        return hits
    lines = src.splitlines()
    rel = os.path.relpath(path)
    if rel.startswith(".."):
        rel = os.path.abspath(path)

    def add(sev, rule, ln, snip, fix):
        text = lines[ln - 1] if 0 < ln <= len(lines) else ""
        if "slop-ok" in text:
            return
        hits.append(Hit(sev, rule, rel, ln, snip.strip()[:140], fix))

    low = src.lower()
    if "@media (prefers-reduced-motion" in low or "prefers-reduced-motion" in low:
        project_flags["reduced_motion"] = True
    if ":focus-visible" in low or "focus-visible:" in low:
        project_flags["focus_visible"] = True
    if re.search(r"@keyframes|animation\s*:|animate-|transition\s*:|\.animate\(|framer-motion|whileinview", low):
        project_flags.setdefault("motion_files", []).append(rel)
    # A reset like `em, i, cite { font-style: normal }` makes semantic <em>/<i>/<cite> upright.
    italic_reset = re.search(r"(?:^|[\s,}])(?:em|i|cite)\b[^{}]*\{[^}]*font-style\s*:\s*normal", low) is not None
    if "corner-shape" in low or "squircle" in low or "cornercurve" in low or ".continuous" in low or "bordercurve" in low:
        project_flags["squircle"] = True

    in_css_block_selector = ""
    for i, line in enumerate(lines, 1):
        l = line.lower()

        # --- emoji
        for m in EMOJI_RE.finditer(line):
            ch = m.group(0)
            if ch == "️":
                continue
            add("ERROR", "emoji", i, line, "Replace emoji with an icon from the one icon set (Lucide/Phosphor). Flags: use SVG flags.")
            break
        _code_comment = re.match(r"\s*(/\*|\*|//|<!--)", line) is not None
        for ch in set(line) & EMOJI_SOFT:
            if (ext in MARKUP or ext in {".js", ".ts"}) and not _code_comment and not re.search(r"/\*.*" + re.escape(ch) + r".*\*/", line):
                if re.search(r"content\s*:", line):
                    continue
                add("WARN", "glyph-as-icon", i, line, f"'{ch}' used as an icon. Use an SVG icon (check, star, arrow) for consistency.")
                break

        # --- banned hues
        for token, (L, C, H) in colors_in(line):
            if banned_hue(L, C, H):
                add("ERROR", "purple-pink-hue", i, line,
                    f"{token} is in the banned purple/violet/indigo/pink range (oklch h={H:.0f}). Use the direction's accent.")
                break
        if TW_BANNED.search(line):
            add("ERROR", "tailwind-purple-pink", i, line, "Remove indigo/violet/purple/fuchsia/pink/rose utilities. Replace Tailwind colors with direction tokens.")

        # --- glitch / iridescent
        if re.search(r"glitch|chromatic|hue-rotate|iridescen|holograph|rgb-split", l):
            add("ERROR", "glitch", i, line, "No glitch/iridescent effects. Use a single-hue light source.")
        if re.search(r"conic-gradient", l) and re.search(r"(red|#f00|hsl\(0)", l):
            add("ERROR", "rainbow", i, line, "No rainbow conic gradients.")

        # --- gradient text
        if re.search(r"background-clip\s*:\s*text|bg-clip-text|-webkit-background-clip\s*:\s*text", l):
            add("WARN", "gradient-text", i, line, "Gradient text is banned except the Night Blue single-hue tonal sweep. Prefer solid ink.")

        # --- blobs / orbs / glows
        if re.search(r"blur-(?:2xl|3xl)", l) and "rounded-full" in l:
            add("ERROR", "blur-orb", i, line, "Decorative blurred orb. Use real imagery, an ASCII/dither field or grain.")
        mb = re.search(r"filter\s*:\s*blur\((\d+)px", l)
        if mb and int(mb.group(1)) >= 40 and "backdrop" not in l:
            add("WARN", "blur-blob", i, line, "Large blur on a shape usually means a decorative blob. Remove unless it is a functional blur.")
        if re.search(r"(aurora|meteors|backgroundbeams|border-?beam|shimmer-?button|spotlight)", l):
            add("ERROR", "effect-kit", i, line, "Aceternity/Magic UI effect components are slop tells. Remove.")
        for m in re.finditer(r"(?:box-shadow|text-shadow)\s*:[^;]*", l):
            decl = m.group(0)
            if re.search(r"\b0\s+0\s+\d{2,}px", decl):
                for _, (L, C, H) in colors_in(decl):
                    if C > 0.06:
                        add("WARN", "color-glow", i, line, "Colored glow shadow. Use neutral shadows or none.")
                        break
        if re.search(r"shadow-\[0_0_", l):
            add("WARN", "color-glow", i, line, "Arbitrary glow shadow. Use neutral shadows or none.")

        # --- fonts
        if "font-family" in l or "fonts.googleapis" in l or "fontfamily" in l or "next/font" in l:
            for f in BANNED_FONTS_HARD:
                if re.search(r"\b" + re.escape(f).replace(r"\ ", r"[\s+]") + r"\b", l):
                    add("ERROR", "cliche-font", i, line, f"'{f}' is a reflex 'alternative' font. Use the direction's pairing.")
            fam = re.search(r"font-family\s*:\s*([^;]+)", l)
            if fam:
                first = fam.group(1).split(",")[0].strip().strip("'\"")
                if first in DEFAULT_FONTS:
                    project_flags.setdefault("default_font_lines", []).append((rel, i, line))
            if "family=inter" in l and "inter+tight" not in l:
                project_flags.setdefault("default_font_lines", []).append((rel, i, line))

        # --- monospace / pixel type for UI (user rule; allowed for code/kbd or when the user asked)
        if re.search(r"font-family\s*:[^;]*\b(mono|monospace|courier|vt323|pixelify|silkscreen|jersey 10|micro 5|departure)", l) \
                or re.search(r"family=(?:[\w+]*mono|vt323|pixelify|silkscreen|jersey\+10|micro\+5)", l) \
                or re.search(r"\bfont-mono\b", l) or re.search(r"--font-mono\s*:", l):
            sel = in_css_block_selector.lower()
            if not re.search(r"\b(code|pre|kbd|samp)\b", sel + " " + l):
                add("ERROR", "mono-type", i, line, "Monospace/pixel type for UI text is banned unless the user asked for it. Use the UI font (tabular-nums for numbers). Mono only for code/kbd. If the user asked, mark slop-ok.")
        # --- status dots before labels
        if re.search(r"(^|>|[\"'`])\s*[\u25CF\u2022\u25C9\u25CB\u2B24]\s*[A-Za-z]", line):
            add("ERROR", "status-dot", i, line, "Colored/bullet dot before a label or status. Remove it, use a status pill with text or an icon.")
        if re.search(r"class(?:name)?\s*=\s*[\"'][^\"']*\b(?:live-?dot|status-?dot|pulse-?dot|dot-indicator|badge-dot)\b", l):
            add("ERROR", "status-dot", i, line, "Status dot element. Remove it, use a status pill with text or an icon.")
        # --- italic / oblique text (user rule: all text upright unless the user asked for italics)
        if re.search(r"font-?style\s*[:=]\s*[\"'`]?\s*(italic|oblique)", l) \
                or re.search(r"\bfont\s*:\s*(italic|oblique)\b", l) \
                or re.search(r"\.italic\(\)|fontstyle\.italic", l) \
                or re.search(r"class(?:name)?\s*=\s*[\"'{`][^\"'`]*(?<![\w-])italic(?![\w-])", l):
            add("ERROR", "italic", i, line, "Italic/oblique text is banned unless the user asked for it. Keep the word upright; emphasize with weight, size, tone, a whole-line font switch or an ink ellipse.")
        elif re.search(r"family=[^&\"']*:ital\b", l):
            add("ERROR", "italic", i, line, "Font URL loads italic styles (ital axis). Load upright styles only.")
        elif not italic_reset and ext in MARKUP and re.search(r"<(?:em|cite|dfn|i)(?:\s[^>]*)?>\s*[^<\s]", line):
            add("ERROR", "italic", i, line, "<em>/<i>/<cite> renders italic by default. Use <strong> or a span, or add `em, i, cite, dfn, var, address { font-style: normal; }`.")

        # --- rounded rectangles (must be squircles)
        if ext in STYLE or ext in MARKUP or ext in {".js", ".ts"}:
            if "{" in line:
                in_css_block_selector = line.split("{")[0]
            for m in re.finditer(r"border-radius\s*:\s*([^;\"'}]+)", l):
                val = m.group(1).strip()
                if re.search(r"var\(--sq|999|9999|50%|100%|\b0(px)?\b|^[0-2]px$|inherit|calc\(var\(--sq", val):
                    continue
                nums = [float(x) for x in re.findall(r"([\d.]+)(?:px|rem|em)", val)]
                if not nums:
                    continue
                if all(n <= 2 for n in nums if True):
                    continue
                sel = in_css_block_selector
                if ".sq" in sel or "corner-shape" in l:
                    continue
                add("ERROR", "rounded-rectangle", i, line,
                    "Rounded rectangle. Add class `sq` and set --sq-r instead (assets/squircle.css). Pills/circles are fine.")
            if "borderradius" in l.replace(" ", "") and ext in {".jsx", ".tsx", ".js", ".ts"}:
                if "bordercurve" not in l and "continuous" not in low:
                    mrn = re.search(r"borderradius\s*:\s*(\d+)", l.replace(" ", ""))
                    if mrn and 2 < int(mrn.group(1)) < 999:
                        add("ERROR", "rounded-rectangle", i, line, "Add borderCurve: 'continuous' (React Native) or use the .sq class.")
            for m in re.finditer(r"class(?:name)?\s*=\s*[\"'`{]([^\"'`}]*)", line, re.I):
                classes = m.group(1)
                if TW_ROUNDED.search(classes + " ") and not re.search(r"(^|\s)sq(\s|$)", classes):
                    add("ERROR", "rounded-rectangle", i, line, "Tailwind rounded-* without squircle. Add `sq [--sq-r:Npx]` and drop rounded-*.")
        if ext == ".swift" and "cornerradius" in l and ".continuous" not in l and "cornercurve" not in low:
            add("ERROR", "rounded-rectangle", i, line, "Use RoundedRectangle(cornerRadius:, style: .continuous) or layer.cornerCurve = .continuous.")
        if ext == ".dart" and "borderradius.circular" in l and "superellipse" not in low and "continuousrectangle" not in low:
            add("ERROR", "rounded-rectangle", i, line, "Use RoundedSuperellipseBorder / ContinuousRectangleBorder.")

        _w = re.search(r"(?<![-\w])width\s*:\s*(\d+)px", l); _h = re.search(r"(?<![-\w])height\s*:\s*(\d+)px", l)
        if _w and _h and _w.group(1) == _h.group(1) and 4 <= int(_w.group(1)) <= 10 \
                and re.search(r"border-radius\s*:\s*(50%|999|9999|100px)", l) and re.search(r"background", l):
            add("WARN", "status-dot", i, line, "Small circle with a fill looks like a status dot. Remove it unless the dot IS data (dot-row/chart/presence).")

        # --- motion & interaction tells
        if re.search(r"transition-all|transition\s*:\s*all", l):
            add("WARN", "transition-all", i, line, "Transition only transform/opacity/colors with a named easing.")
        if re.search(r"hover:scale-1\d\d|whilehover=\{\{\s*scale:\s*1\.0[3-9]|hover:-translate-y", l):
            add("WARN", "hover-lift", i, line, "Hover lift/scale on cards is a slop tell. Hover only on interactive elements, subtly.")
        if re.search(r"marquee|animate-scroll|animate-infinite-scroll", l):
            add("WARN", "marquee", i, line, "No infinite marquees. Use a static logo row or cell grid.")
        if re.search(r"typewriter|typed\.js|animate-typing|rotating-?words?", l):
            add("ERROR", "typewriter", i, line, "No typewriter/rotating headlines. Use a static, specific headline.")
        if re.search(r"countup|count-up|animatenumber", l):
            add("WARN", "count-up", i, line, "No count-up numbers.")
        if re.search(r"bounce|elastic|spring\(", l) and "animation" in l:
            add("WARN", "bouncy-easing", i, line, "No bounce/elastic easing on UI. Use cubic-bezier(0.22,1,0.36,1).")
        if re.search(r"outline\s*:\s*(none|0)\b|outline-none", l):
            project_flags.setdefault("outline_none", []).append((rel, i, line))
        if re.search(r"border-l-4|border-left\s*:\s*[3-9]px", l):
            add("WARN", "side-stripe", i, line, "Thick colored left border. Remove unless it encodes status/selection.")
        if re.search(r"\bsparkles\b|<sparkles|lucide-sparkles|data-lucide=\"sparkles\"", l):
            add("WARN", "sparkles-ai", i, line, "Sparkles-as-AI is a tell. Label the action instead.")
        if re.search(r"bg-grid|grid\.svg|mask-image:\s*radial-gradient\(ellipse", l):
            add("WARN", "decor-grid", i, line, "Decorative masked grid background. Use only a meaningful structure texture.")
        if "most popular" in l and "scale-105" in low:
            add("WARN", "pricing-template", i, line, "Template pricing (Most popular + scale-105). Use a crafted pricing form.")
        if re.search(r"from-\w+-\d+\s+(?:via-\w+-\d+\s+)?to-\w+-\d+", l) and re.search(r"bg-gradient-to", l):
            add("WARN", "tw-gradient", i, line, "Tailwind gradient. Max one meaningful gradient per page; never purple/pink.")
        if re.search(r"(?<!repeating-)linear-gradient\(135deg", l):
            add("WARN", "135deg-gradient", i, line, "135deg is the default AI gradient angle. Tie direction to a light source or remove.")

        if re.search(r"href\s*=\s*[\"']#[\"']", l):
            add("WARN", "dead-link", i, line, "href=\"#\" dead link. Point to a real section id or page, or use a <button>.")

        for mp in ([] if re.search(r"<path|\bd=\"|viewBox|Path2D|[\"']M-?\d", line) else re.finditer(r"(?<![\w#.-])(\+?\d{1,3}[\s.-])?\(?0?\d{2,4}\)?[\s.-]\d{3,4}[\s.-]\d{3,4}(?![\w.-])", line)):
            num = re.sub(r"\D", "", mp.group(0))
            if re.search(r"\d{4}[ -]\d{4}[ -]\d{4}", line) or "card" in l or "cvc" in l:
                break  # card-number placeholders, not phones
            fictional = re.search(r"(1632960|1614960|1134960|1174960|1184960|1214960|1314960|1514960|2079460|2890180|7700900|55501\d\d|5550\d{3})", num)
            if len(num) >= 9 and not fictional:
                add("WARN", "real-phone", i, line, "Phone number may be real. Use reserved fictional ranges (UK 0161 496 0xxx / 020 7946 0xxx / 07700 900xxx, US 555-01xx) or the user's real number.")
                break

        # --- placeholder data (any file type)
        for p in PLACEHOLDERS:
            if re.search(p, l):
                add("ERROR", "placeholder", i, line, "Placeholder content. Use realistic, domain-specific content.")
                break

    # --- copy checks (visible text)
    texts: list[tuple[int, str, str]] = []
    if ext in {".html", ".htm", ".vue", ".svelte", ".astro"}:
        p = TextExtractor()
        try:
            p.feed(src)
        except Exception:
            pass
        texts = p.chunks
        for sm in re.finditer(r"<script\b[^>]*>(.*?)</script>", src, re.S | re.I):
            start_line = src[:sm.start(1)].count("\n") + 1
            for j, sl in enumerate(sm.group(1).splitlines()):
                for m in re.finditer(r"([\"'`])((?:(?!\1).){12,}?)\1", sl):
                    t = m.group(2)
                    if len(t.split()) >= 3 and not re.search(r"[{}();=<>]|\$\{|\b(?:px|rem|var\(|rgba?\(|translate|cubic-bezier|querySelector)", t):
                        texts.append((start_line + j, "", t))
        if ext in {".html", ".htm"} and "<html" in low:
            if not p.has_title:
                add("WARN", "meta", 1, "<title> missing", "Add a real <title>.")
            if not p.has_desc:
                add("WARN", "meta", 1, "meta description missing", "Add <meta name=\"description\">.")
    elif ext in {".jsx", ".tsx"}:
        for i, line in enumerate(lines, 1):
            for m in re.finditer(r">([^<>{}]{3,})<", line):
                texts.append((i, "", m.group(1)))
            for m in re.finditer(r"[\"'`]([A-Za-z][^\"'`]{6,})[\"'`]", line):
                s = m.group(1)
                if " " in s and not re.search(r"[{}();=]|\b(?:px|rem|var\(|flex|grid|bg-|text-)", s):
                    texts.append((i, "", s))

    words_total = 0
    emdash = 0
    for ln, ctx, t in texts:
        tl = html.unescape(t).lower()
        words_total += len(tl.split())
        emdash += t.count("—")
        if ctx in ("h1", "h2", "h3") and "—" in t:
            add("ERROR", "emdash-headline", ln, t, "No em dashes in headlines.")
        for w in BANNED_WORDS:
            if re.search(r"(?<![\w-])" + re.escape(w) + r"(?![\w-])", tl):
                add("ERROR", "banned-word", ln, t, f"Banned word '{w}'. Say the specific thing instead.")
                break
        for ph in BANNED_PHRASES:
            if re.search(ph, tl):
                add("ERROR", "banned-phrase", ln, t, "Template phrase. Rewrite with a claim only this product can make.")
                break
        if ctx in ("button", "a") and tl.strip(" →↗> ") in GENERIC_CTAS:
            add("WARN", "generic-cta", ln, t, "Generic CTA. Use verb + object ('Plan my trip', 'Book a seat').")
        if re.search(r"\b(10k\+|50k\+|1m\+|99\.9+%|24/7|10x|500\+ integrations|50\+ countries)", tl):
            add("WARN", "round-metrics", ln, t, "Round template metric. Use real or irregular, contextual numbers.")
        if re.search(r"(\b\w+\.\s+){2}\w+\.\s*$", t.strip()) and len(t.split()) <= 6:
            add("WARN", "triad", ln, t, "Staccato triad ('Fast. Simple. Secure.'). Use one concrete claim.")
    if words_total > 0 and emdash > max(1, words_total // 300):
        add("WARN", "emdash-density", 1, f"{emdash} em dashes / {words_total} words", "Max ~1 em dash per 300 words. Use periods, commas, colons, middots.")
    return hits


def finalize(project_flags: dict) -> list[Hit]:
    hits = []
    if project_flags.get("motion_files") and not project_flags.get("reduced_motion"):
        f = project_flags["motion_files"][0]
        hits.append(Hit("ERROR", "reduced-motion", f, 1, "animations without prefers-reduced-motion",
                        "Add a @media (prefers-reduced-motion: reduce) block."))
    if project_flags.get("outline_none") and not project_flags.get("focus_visible"):
        f, ln, line = project_flags["outline_none"][0]
        hits.append(Hit("ERROR", "focus", f, ln, line.strip()[:140], "outline:none without a :focus-visible replacement."))
    dfl = project_flags.get("default_font_lines", [])
    if dfl and not project_flags.get("has_display_font"):
        f, ln, line = dfl[0]
        hits.append(Hit("WARN", "default-font", f, ln, line.strip()[:140],
                        "Inter/Roboto/Arial/system as the primary face. Use the direction's font pairing (system SF allowed for native iOS only)."))
    return hits


def walk(paths):
    for p in paths:
        if os.path.isfile(p):
            yield p
            continue
        for root, dirs, files in os.walk(p):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
            for fn in files:
                if fn in SKIP_FILES or ".min." in fn:
                    continue
                if os.path.splitext(fn)[1].lower() in EXTS:
                    yield os.path.join(root, fn)


def main(argv):
    strict = "--strict" in argv
    as_json = "--json" in argv
    paths = [a for a in argv if not a.startswith("--")]
    if not paths:
        print(__doc__)
        return 2
    flags: dict = {}
    files = list(walk(paths))
    # detect a non-default display font anywhere (any font-family whose first family isn't default)
    for f in files:
        try:
            s = open(f, encoding="utf-8", errors="replace").read().lower()
        except OSError:
            continue
        for m in re.finditer(r"font-family\s*:\s*([^;]+)", s):
            first = m.group(1).split(",")[0].strip().strip("'\"")
            if first and first not in DEFAULT_FONTS and not first.startswith("var(") and first not in ("inherit", "-apple-system", "system-ui", "ui-monospace", "monospace"):
                flags["has_display_font"] = True
    hits: list[Hit] = []
    for f in files:
        hits += scan_file(f, flags)
    hits += finalize(flags)

    errors = [h for h in hits if h.severity == "ERROR"]
    warns = [h for h in hits if h.severity == "WARN"]
    if as_json:
        print(json.dumps([asdict(h) for h in hits], indent=2))
    else:
        if not hits:
            print(f"slop_check: clean ({len(files)} files)")
        for h in sorted(hits, key=lambda h: (h.severity != "ERROR", h.file, h.line)):
            print(f"{h.severity:5} {h.rule:20} {h.file}:{h.line}\n      {h.snippet}\n      fix: {h.fix}")
        if hits:
            print(f"\nslop_check: {len(errors)} error(s), {len(warns)} warning(s) in {len(files)} file(s). "
                  "Fix them all and re-run.")
    return 1 if errors or (strict and warns) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
