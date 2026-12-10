# Components

These are recipes for the pieces the reference posts are built from. Copy a recipe, then re-token it to the chosen direction's palette and type. Every rounded box uses the squircle (`.sq`). Every icon comes from one icon set.

## Contents
1. [Base tokens](#1-base-tokens)
2. [Squircle on every platform](#2-squircle-on-every-platform)
3. [Icons](#3-icons)
4. [Buttons](#4-buttons)
5. [Navigation](#5-navigation)
6. [Headline treatments](#6-headline-treatments)
7. [Cards and surfaces](#7-cards-and-surfaces)
8. [Data and micro-viz](#8-data-and-micro-viz)
9. [Mobile patterns](#9-mobile-patterns)
10. [App shell patterns](#10-app-shell-patterns)
11. [Agent and AI patterns](#11-agent-and-ai-patterns)
12. [Footer patterns](#12-footer-patterns)
13. [Motion](#13-motion)
14. [States](#14-states)

---

## 1. Base tokens

Put these in `:root`, then override color and font per direction.

```css
:root {
  /* spacing: tight groups, generous separations */
  --s-1: 4px;  --s-2: 8px;  --s-3: 12px; --s-4: 16px; --s-5: 24px;
  --s-6: 32px; --s-7: 48px; --s-8: 72px; --s-9: 112px; --s-10: 160px;

  /* type scale (marketing, ratio ~1.333; set the hero by hand) */
  --t-12: 0.75rem; --t-13: 0.8125rem; --t-15: 0.9375rem; --t-17: 1.0625rem;
  --t-20: 1.25rem; --t-24: 1.5rem; --t-32: 2rem; --t-44: 2.75rem;
  --t-60: 3.75rem; --t-80: 5rem; --t-hero: clamp(3rem, 7vw, 6.5rem);

  /* motion */
  --ease-out: cubic-bezier(0.22, 1, 0.36, 1);
  --ease-in-out: cubic-bezier(0.65, 0, 0.35, 1);
  --dur-1: 140ms; --dur-2: 220ms; --dur-3: 360ms; --dur-4: 600ms;

  /* layout */
  --measure: 62ch;
  --gutter: clamp(20px, 4vw, 56px);
}

html { -webkit-font-smoothing: antialiased; text-rendering: optimizeLegibility; }
/* Numbers: proportional figures by default. Use tabular-nums ONLY in aligned columns (tables, ledgers,
   keypads). Never use stylistic sets that add slashed zeros or wide colons: they read as monospace. */
.num-col { font-variant-numeric: tabular-nums; }
h1, h2, h3 { text-wrap: balance; }
p { text-wrap: pretty; max-width: var(--measure); }
```

Load fonts from Google Fonts or Fontshare with `display=swap`. Preload the display face.

---

## 2. Squircle on every platform

| Platform | How |
|---|---|
| Web (any) | `assets/squircle.css` + `assets/squircle.js`. Add class `sq` and `--sq-r: 18px`. Chromium uses native `corner-shape: squircle`; other browsers get a clip-path fallback. |
| Tailwind | Add a `.sq` utility in `@layer components` from squircle.css, and use `[--sq-r:18px]`. Never `rounded-xl`, `rounded-2xl` or `rounded-3xl` alone. |
| React | The same CSS. Import squircle.js once in the root layout (`useEffect(() => import('./squircle.js'), [])`). |
| SwiftUI | `RoundedRectangle(cornerRadius: 22, style: .continuous)`, `.clipShape(.rect(cornerRadius: 22, style: .continuous))` |
| UIKit | `layer.cornerCurve = .continuous` |
| React Native | `borderRadius: 22, borderCurve: 'continuous'` (iOS) |
| Flutter | `RoundedSuperellipseBorder(borderRadius: BorderRadius.circular(22))` (3.32+) or `ContinuousRectangleBorder(borderRadius: BorderRadius.circular(44))` |
| Jetpack Compose | `AbsoluteSmoothCornerShape` (the smooth-corner-rect library), or a custom `Shape` built from `squirclePath`. |
| Figma | Corner radius + **corner smoothing 60%** (the iOS preset). |
| SVG | `window.squirclePath(w, h, r)` from squircle.js. |

**Mixing squircles and sharp corners:** in Ember Signal and Terminal Paper, buttons, nav cells and tags are sharp (0–2px), while containers that hold content (cards, panels, the seat map, sheets, images) are squircles (`--sq-r` 14–20). In every other direction everything rounded is a squircle and buttons are pills or squircles.
**Which radius for what:** icon tiles 22% of their size; chips 8–10; inputs and rows 12; cards 16–22; hero panels and sheets 24–32; device frames 44+.
**What's exempt:** pills (`border-radius: 999px`), circles, and sharp 0–2px corners (Terminal Paper, Ember Signal buttons).
**Concentric radius (mandatory for a box directly nested in another with a small, even gap: a button in a card, an image in a card, a sheet inset in a screen, a segment in a segmented control, a chip in an input).** It doesn't apply to cards that simply sit in a page or a device screen with large margins; give those their own role radius:
```
inner radius = outer radius − outer border width − padding between them
floor:         never below outer radius ÷ 2   (otherwise large padding makes the inner corners go square)
```
Example: card `--sq-r: 12px`, 1px border, 4px padding → button `--sq-r: 7px`. Card 24px with 12px padding → inner 12px. Card 12px with 11px padding → 12 − 1 − 11 = 0, so use the floor: 6px.
With equal radii the two corner arcs have different centers, so the visible gap swells at the corner (4px becomes ~5.7px). Concentric corners share one center, so the gap stays even all the way around. Compute it per nesting level; in CSS: `--sq-r: max(calc(var(--outer-r) - var(--outer-b) - var(--pad)), calc(var(--outer-r) / 2))`.
Source: post 37 (Charles Liu / Diego Haz).

---

## 3. Icons

- **Use one set per product.** Default: **Lucide** at stroke 1.5. Alternatives: **Phosphor** (regular or duotone), **Tabler**, **Remix**, **SF Symbols** (native iOS only). Never mix sets.
- Sizes: 16 (inline), 18–20 (UI), 24 (nav or tab bar), 28–32 (feature). Stroke 1.5 at 20+ px; 1.75 at 16 px.
- Color: `currentColor`. Icons inherit text color; never a random hue per icon.
- Web: inline SVG, or `lucide` via CDN (`<script src="https://unpkg.com/lucide@latest"></script>` + `<i data-lucide="calendar"></i>` + `lucide.createIcons()`), or `lucide-react`.
- **Brand logos** (Gmail, Slack, Stripe…): use real marks from Simple Icons (`https://cdn.simpleicons.org/<slug>/<hex>`) or the brand's own SVG. Never redraw them.
- **Banned as filler:** Sparkles, Zap, Rocket, Bot, Cpu, Shield-check, Wand. Use them only where they literally mean the thing.
- **Icon containers:**
  - dashed ring: 40px circle, 1.5px dashed stroke in the category hue, icon inside (Quiet Utility);
  - solid squircle tile: 28–32px, a category color fill, white glyph (sidebars);
  - light circle: 36px, `--surface-2` (list rows);
  - none: inline beside text. This is the default for feature titles.

Emoji are never used. Not in copy, not in buttons, not as bullets, not in toasts. If a flag is needed, use a flag icon set (`flag-icons`) or an SVG flag, not the emoji.

---

## 4. Buttons

Each page has one primary action style, one secondary style and text links. Labels are verb + object.

```css
/* Black pill: Quiet Utility, Painted Horizon, most directions */
.btn-pill { height: 52px; padding: 0 24px; border-radius: 999px; background: var(--ink); color: #fff;
  font: 500 var(--t-15)/1 var(--font-ui); display: inline-flex; align-items: center; gap: 8px;
  transition: transform var(--dur-1) var(--ease-out), background var(--dur-2) var(--ease-out); }
.btn-pill:hover { background: color-mix(in oklab, var(--ink) 88%, white); }
.btn-pill:active { transform: scale(0.98); }
.btn-pill.full { width: 100%; justify-content: center; height: 56px; }

/* Secondary pill */
.btn-soft { background: var(--surface-2); color: var(--ink); }

/* Split CTA: pill + detached arrow circle (Painted Horizon) */
.btn-split { display: inline-flex; gap: 6px; }
.btn-split .circle { width: 52px; height: 52px; border-radius: 50%; display: grid; place-items: center;
  background: inherit; } /* same fill as the pill, icon: arrow-up-right */

/* Square (Terminal Paper, Ember Signal) */
.btn-square { height: 44px; padding: 0 18px; border-radius: 2px; background: #2B2B2B; color: #fff;
  font: 500 14px/1 var(--font-ui); } /* var(--font-mono) only in opt-in Terminal Paper */
.btn-square.light { background: #fff; color: #0A0A0A; }

/* Bottom-lip 3D button (Verdant green, Outly black) */
.btn-lip { --sq-r: 12px; /* element also gets class="sq" */ background: var(--accent); color: #fff;
  box-shadow: inset 0 -3px 0 rgba(0,0,0,.22), 0 1px 2px rgba(0,0,0,.12); }
.btn-lip:active { box-shadow: inset 0 -1px 0 rgba(0,0,0,.22); transform: translateY(1px); }

/* Bevel charcoal (Coltax, Native) */
.btn-bevel { background: linear-gradient(#3A3A3A, #1F1F1F); color: #fff; --sq-r: 10px; /* + class sq */
  box-shadow: inset 0 1px 0 rgba(255,255,255,.14), 0 0 0 1px #111, 0 6px 14px -6px rgba(0,0,0,.5); }

/* Glossy cream (Tactile Desk) */
.btn-cream { background: linear-gradient(#FFFDF7, #F3EAD8); color: #3A2E1F; border-radius: 999px;
  box-shadow: inset 0 1px 0 #fff, 0 0 0 1px #D9B98A, 0 0 0 3px #F6EBD7, 0 10px 20px -10px rgba(120,80,20,.35); }

/* Glossy blue (Neura) */
.btn-gloss { background: linear-gradient(#69A8FF, #3C82F6); color: #fff; --sq-r: 12px; /* + class sq */
  box-shadow: inset 0 1px 0 rgba(255,255,255,.45), 0 0 0 1px #2F6FE0; }
```

**Store and auth buttons:** "Continue with Google" (black pill with the G mark), "Continue with Apple" (`--surface-2` with the Apple mark), "Continue with Email" (text + mail icon). The order is fixed. Real brand marks only.

---

## 5. Navigation

| Variant | Spec | Direction |
|---|---|---|
| **Segmented block** | Logo in its own boxed tile, plus a joined bar of links with the active tab in a lighter inset square. Dark `#1A1A1A`/`#2A2A2A`, or light. | Ember Signal, Luma |
| **Three pills** | [logo pill] [links pill with active chip] [CTA pill ↗], translucent `rgba(255,255,255,.08)` with a 1px `rgba(255,255,255,.12)` border on photos | Painted Horizon (night) |
| **Outlined link pill** | Links inside one thin outlined pill, centered; logo left; square CTA right | Landscape + Product |
| **Gutter nav** | A bordered cell row: logo cell / links / CTA cell, with the active link underlined (2px) | Terminal Paper |
| **Center wordmark** | "About" link with arrow icon left, wide-letter logo centered, white square button right | Night Blue |
| **Frosted bar** | A full-width white bar at 80% + `backdrop-filter: blur(16px)`, with links centered | Painted Horizon (oil) |
| **Minimal** | Logo left, white pill CTA + white circle hamburger right | Painted Horizon (day) |
| **Floating search** | A dark pill fixed bottom-center: `☰ Search /` with a kbd chip | Component libraries, docs |

**Mobile (every nav needs one):** under 720px, keep the logo and ONE primary action visible. Move the links into a menu: a square or pill "Menu" button opens a full-height sheet (the direction's bg, links at 32–40px display size, the CTA at the bottom, and a close button where the menu button was). For segmented navs, an alternative is a horizontally scrollable segmented bar under the header with the active tab scrolled into view. Never just hide the links with no route to them.

**Announcement bar (optional):** a thin 32px bar in the accent: `[New] Introducing Instant Treasury →`. Only for a real announcement.

---

## 6. Headline treatments

Use at most ONE of these per page, and only when it carries meaning (`anti-slop.md` §2). Every word stays upright: no italic or oblique text in any treatment (hard rule 5). Add `em, i, cite, dfn, var, address { font-style: normal; }` to the base CSS of every web build.

```html
<!-- Two-tone lines: a dim line plus a bright line (no italics, no color word) -->
<h1 class="h-two"><span>Nothing noisy.</span> Everything measured.</h1>
<style>.h-two span{color:var(--ink-3);display:block}</style>

<!-- Font switch between lines (Zuno) -->
<h1><span class="sans-light">Make room for more</span><br><span class="serif">meaningful work.</span></h1>

<!-- Hand-drawn ellipse around a word (GrowthOS) -->
<h1>Turn happy customers into instant <span class="circled">trust<svg viewBox="0 0 200 80" preserveAspectRatio="none" aria-hidden="true"><path d="M8 44C12 14 92 4 150 10c48 5 50 40 12 56-40 16-128 14-150-8C2 50 20 30 60 22" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg></span>.</h1>
<style>.circled{position:relative;display:inline-block}
.circled svg{position:absolute;inset:-18% -10%;width:120%;height:136%;color:var(--accent)}</style>

<!-- Inline media pill between words (Roava) -->
<h2>Every <img class="pill-img sq" src="beach.jpg" alt=""> journey, planned <img class="pill-img sq" src="traveller.jpg" alt=""> around you</h2>
<style>.pill-img{display:inline-block;height:.8em;width:1.9em;object-fit:cover;vertical-align:-.08em;--sq-r:.4em;border-radius:999px}</style>

<!-- Inline icon tile in the headline (Coltax): a squircle tile with an icon, ~0.9em -->
<!-- Tilted label chip (Verdant): a chip with icon + upright serif word (never italic), rotate(-2deg), tinted bg -->
<!-- Torn highlighter strip (Ardent): a word on a yellow strip with clip-path jagged edges + a slight shadow -->
```

Typesetting:
- Display tracking −0.02 to −0.04em, line-height 0.95–1.05.
- Max 2–3 lines. Balance with `text-wrap: balance`.
- Headline weight follows the direction: light/regular for Painted, Landscape and Night; semibold for Quiet and Tactile; heavy caps for Playful; tight display grotesk or sharp serif for Ember and Terminal.

---

## 7. Cards and surfaces

```css
.card { /* + .sq */ --sq-r: 20px; background: var(--surface); padding: var(--s-5); }
/* Choose ONE of: hairline, elevation, tonal. Never all three. */
.card.hairline { border: 1px solid var(--line); }
.card.raised   { /* wrap in .sq-shadow */ }
.card.tonal    { background: var(--surface-2); }
```

- **Grouped list (iOS)**: one white `.sq` card, rows 52–60px, hairline `::after` inset by the icon width.
- **Inset UI card** (Classical, Landscape): the image fills the card; a white UI card is inset 24px from the edges and anchored bottom or center; caption text in white over the image at the bottom-left.
- **Card on slab** (pricing, post 35): a white sheet on a colored base, where the base peeks out 64px below with the CTA inside. A soft colored glow under the base (the direction's accent at 30%, blur 40px) is the ONE allowed glow, and never purple.
- **Inset header card** (post 35c): an outer `--surface-2` shell 8px padding, an inner white squircle holding icon / name / description / price, and the checklist below on the shell.
- **Bezel panel** (Tactile): a 14px white bezel around an inner squircle with a texture; the hero lives inside.
- **Bento**: a 12-col grid; the most important tile spans 7–8 cols and 2 rows; every tile has real media; gaps 12–16px.
- **Frosted caption card** (on photos): `background: rgba(255,255,255,.12); backdrop-filter: blur(14px) saturate(1.2); border:1px solid rgba(255,255,255,.18)`. One per view.

---

## 8. Data and micro-viz

Never use default chart-library styling. Build these with plain SVG/CSS, or restyle the library to match.

- **Tick meter (linear)**: N vertical ticks (2px wide, 14–18px tall, gap 3px). Filled ones in ink (or white on color), the rest at 30% opacity. An optional taller marker tick with a `▲` caret. Endpoint labels underneath: "2h 14m used" / "Goal 3h".
- **Tick ring**: 60 ticks around a circle (rotate each), with progress-colored ticks for the elapsed part, a dot at the head, and the time in the center (`31:20` with seconds in `--ink-3`).
- **Radial tick gauge**: a half-circle of ticks with the value big at the left ("86%").
- **Dot-row progress**: a row of 10–14 dots (10px): filled ink = done, accent = due now, hollow ring = upcoming. Legend: "9 kept · 2 due today · 3 upcoming".
- **Dot-matrix histogram**: columns of stacked 6px squares with a 2px gap; inactive in `--line`.
- **Hatched bars**: inactive bars filled with `repeating-linear-gradient(135deg, var(--line) 0 2px, transparent 2px 6px)`; the selected bar solid accent with a floating pill label `82% · 14/17`; a dashed target line plus a colored end tag.
- **Mirrored waveform**: thin bars above and below a baseline; gray with the active cluster in ink; tooltip card.
- **Segmented allocation bar**: 4–5 chunky segments with 4px gaps and squircle ends, plus a legend of small squircle swatches (10px) with labels.
- **Highlighted bar chart**: all bars `--surface-2` with ONE bar in the accent, value labels above every bar, the accent label colored.
- **Split progress**: logged (blue) / planned (orange) / free (hatched) in one bar.
- **Big numbers**: the number 600 tabular; the unit or decimals smaller and lighter; the delta as a tinted pill `↑ +4.2%` with "vs last month" in gray.
- **Status pills**: 22px tall, 8px horizontal padding, tinted bg + darker text in the same hue, an optional 12px icon. Never a bare colored dot. Hues: green (done, paid, active), orange (pending, due), red (overdue, at risk), blue (in progress, info), gray (draft).

Data must be domain-real: irregular, with some negatives, and labelled in the product's vocabulary.

---

## 9. Mobile patterns

Frame: 390×844 or 430×932. Safe areas respected. Status bar `9:41`.

- **Onboarding step**: back chevron + a thin progress bar (or "2/12 STEPS" + a ring), header art (icon cluster, a single 3D object, or a photo card with neighbours peeking), a question headline ("Which apps matter most?"), a subline that explains the consequence, options, and a pinned black pill. Skip top-right as a text link.
- **Options**: a ranked list (numbered black circles), wrapping chips (radio + label + flag or icon), a 2×2 tile grid, or full-width outlined rows. Choose by count: under 5 → rows/tiles; 5–15 → chips; 15+ → searchable list.
- **Typographic wheel picker**: 32–64px bold items, the selected one ink + `→`, neighbours fading in opacity AND `filter: blur()` with distance, `perspective` + `rotateX` per item. A live context chip at the bottom (currency for country).
- **Amount entry**: a giant amount with a caret, a microcopy line, a "+ Add a note" chip, a source selector card, a pinned CTA, and a bare-numeral keypad (no key boxes).
- **Review sheet**: grabber, title + X, an avatar, a big amount, key–value rows, a fine-print line, primary + secondary.
- **Success**: one object (a coin with a check), "£120.00 sent", a human line, a status timeline with check circles + timestamps, Done + Share.
- **Hold to confirm**: a row fills L→R with the tint over 3s; "Keep holding" right; release cancels. Haptic note in the handoff.
- **Intercept / pause screen**: the app icon in a breathing ring, "Breathe in… 3s", a title, a context line, a count pill, intent options, the primary "Back to work" and a disabled delayed secondary.
- **Floating tab bar**: a white pill (or dark), an active chip with icon + label, the rest icons only; a separate circular FAB.
- **Dark onboarding (Ember)**: near-black with a bottom radial ember glow, ONE 3D object, a 2-line white title (no eyebrow above it), a white pill.

---

## 10. App shell patterns

- **Icon rail + sidebar**: a 52px rail with colored squircle app or project icons; a 240px sidebar with a workspace switcher, primary items, small sentence-case group labels in `--ink-3`, a nested tree with curved connector lines (`border-left` + `border-bottom-left-radius` on an `::before`), right-aligned counts, and a bottom workspace or trial card.
- **Top bar**: breadcrumb, a center search with a `⌘K` kbd, and on the right outline secondary + solid primary + an avatar stack.
- **Kanban column**: a header with icon + name + count + `···`; cards; a dashed "+ Add …" footer.
- **Table**: 44px rows, hairlines, avatar + name, status pill, right-aligned numbers, sticky header, row hover in `--surface-2`.
- **Blurred quick-action menu**: the trigger "+" toggles `.qa-open` on the root → `main { filter: blur(28px) saturate(.9); transition: filter var(--dur-3) var(--ease-out) }` plus 4 tiles (120×120, `.sq`, `rgba(240,240,240,.7)`, icon top-left, two-line verb bottom-left) staggered in with 40ms delays (translateY 12px → 0, opacity); the hovered tile turns `#fff` with elevation; a dark circle "×" replaces the "+".

---

## 11. Agent and AI patterns

The AI never gets a sparkle icon or a purple gradient. It is shown by what it does.

- **Agent composer** (hero object): a white `.sq` box (radius 16–20) with a real task as the placeholder ("Summarize unread emails into a report every morning." / "What should your agent handle?"), removable context chips (`customer data ×`), a tool row (`+`, "Set rules", "▷ Run workflow", a model dropdown), mic, and a circular or square send button. Under it, an attached tray in a darker translucent tone with app icons + "Connect your apps to do more".
- **Agent panel** (in-app): a greeting with the user's name, a scope line, 4–6 suggestion chips with icons, and the input at the bottom.
- **Live status line**: one line under an action that updates with progress, with an icon (progress ring, then check): "2 saved · 1 more for a good start" → "4 saved · Your agent is taking notes".
- **Loading state with brand metaphor**: a brand glyph + "Saddling up…" (Lio), never a generic spinner + "Thinking...".
- **Agent tree / workflow canvas**: nodes as white cards with icon + title + status, connector lines, green "Success" chips on edges, a config side panel.
- **"Your week, summarized" card**: a short summary + a black "Generate recap" + "Later".

---

## 12. Footer patterns

Never the default 4 columns on gray with "© Acme. All rights reserved." Use one of:
- **Giant wordmark**: the brand name filling the container width, bleeding off the bottom; faint tint on light, or a gradient fill within the direction's palette on dark; small links above. Size it from the character count, not a fixed vw: `font-size: calc(100cqi / (N × w))`, with `container-type: inline-size` on the footer, N = the number of characters and w = the font's average advance (~0.55 for grotesks, ~0.42 for condensed faces, ~0.62 for mono, ~0.75–0.9 for wide pixel faces). Cap the height too: `max-height` of about 38vh, or crop it with `overflow:hidden` on a fixed-height band, so a condensed face doesn't become a giant slab. Then confirm in the screenshot that no letter is clipped horizontally (only the bottom may bleed).
- **Scene footer**: the illustrated or photographic scene (desert road, meadow) with the logo and links laid on it.
- **Contact footer**: "Say hello" + email link, live meta ("CURRENTLY PLANNING Kyoto in October", "RIGHT NOW Lisbon, 11:02 AM"), a newsletter pill input, big circle social buttons.
- **Operator footer** (dark): caps column headers (only links that exist), an "All systems operational" line with a check icon, a contact row.

---

## 13. Motion

- **One entrance moment per page.** The hero elements fade + translate 8–12px in sequence (60–80ms stagger, `--dur-4`, `--ease-out`). Nothing else animates on scroll by default.
- **Allowed scroll motion:** a statement paragraph revealing word by word (dim → ink), and a product UI rising slightly from behind a foreground element. Both must explain something.
- **Interaction motion:** press `scale(.98)`; sheets slide up with `--ease-out` 360ms; the quick-action blur; picker wheels with inertia; hold-to-confirm fill.
- **Signature toy** (optional, one): tied to the product's meaning (rain + umbrella for weather).
- **Gooey preloader → circle reveal** (post 38). Use it only as the page's signature moment on brand, portfolio, editorial or hospitality sites where the hero image is the point. Never on apps, dashboards or SaaS. It must be short and skippable:
  - total ≤ 2.2s, and shown once per session (`sessionStorage`);
  - skipped entirely under reduced motion;
  - the page is already loaded underneath (it is choreography, not a real wait).

  Sequence:
  1. On `#141414`, 6–8 white dots (8–28px) drift in from scattered positions.
  2. An SVG goo filter makes them melt into one 56px circle at the center as they meet.
  3. A large tabular counter rolls 00 → 25 → 50 → 75 → 100 like an odometer (digits slide vertically), traveling along the bottom edge from left to right.
  4. The circle briefly shows the brand mark, then the hero photo fades in *inside* it.
  5. The circle expands with `clip-path: circle()` from 28px to 150% to become the full-bleed hero. The headline ("Routes for the slow season.", serif, bottom-left) fades up 8px.
  ```html
  <svg width="0" height="0" aria-hidden="true"><filter id="goo"><feGaussianBlur in="SourceGraphic" stdDeviation="10" result="b"/>
    <feColorMatrix in="b" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 22 -10" result="g"/><feComposite in="SourceGraphic" in2="g" operator="atop"/></filter></svg>
  <div class="pre" aria-hidden="true"><div class="dots" style="filter:url(#goo)"><i></i><i></i><i></i><i></i><i></i><i></i><i></i></div>
    <div class="count num"><span>00</span></div></div>
  <style>
  .pre{position:fixed;inset:0;background:#141414;z-index:100;display:grid;place-items:center}
  .dots{position:relative;width:340px;height:340px}.dots i{position:absolute;left:50%;top:50%;width:var(--d);height:var(--d);margin:calc(var(--d)/-2);border-radius:50%;background:#F4F2EE}
  .count{position:absolute;bottom:4vh;left:4vw;font:500 clamp(64px,9vw,140px)/1 var(--font-display);color:#F4F2EE;overflow:hidden;height:1em}
  .hero-reveal{clip-path:circle(28px at 50% 50%);transition:clip-path 1.1s cubic-bezier(0.83,0,0.17,1)}
  .hero-reveal.open{clip-path:circle(150% at 50% 50%)}
  </style>
  ```
  ```js
  // dots: random start → center via WAAPI; counter: step through 00/25/50/75/100 sliding each digit (translateY 100% → 0)
  // and moving .count's left from 4vw to calc(100% - 4vw - width); then add .open to the hero wrapper and remove .pre.
  ```
- Always:
```css
@media (prefers-reduced-motion: reduce) { *, *::before, *::after { animation-duration: .01ms !important;
  animation-iteration-count: 1 !important; transition-duration: .01ms !important; scroll-behavior: auto !important; } }
```

---

## 14. States

Every data-driven view ships with:
- **Loading**: skeletons shaped like the content (squircle blocks in `--surface-2` with a 1.2s opacity pulse, reduced-motion safe).
- **Empty**: what it is, plus the next action as a button ("No trips yet. Plan your first one" + "Plan a trip"). An icon is optional; never an emoji or an illustration of a sad box.
- **Error**: the cause and the fix, inline, near the source ("Card declined by your bank. Try another card or contact Monzo."). No "Oops!".
- **Disabled**: 40% opacity plus a reason on hover or tap where useful ("Open for 5 min · wait 10s").
- **Pending**: the button label changes to the progressive verb ("Sending…") with a small inline spinner, and keeps its width.
- **Long content**: truncate with ellipsis plus a title attribute; numbers never wrap.
- **Focus**: `:focus-visible { outline: 2px solid var(--accent, var(--ink)); outline-offset: 2px; }`
