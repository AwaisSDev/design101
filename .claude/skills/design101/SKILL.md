---
name: design101
description: Design 101 is a design system and build workflow for websites, landing pages, web apps, dashboards and mobile (iOS) app screens that look hand-designed by a top product designer and never like AI slop. Use it whenever the user asks to design, build, redesign or restyle any UI, page, site, app screen, component, onboarding, pricing page, dashboard or prototype, even if they just say "make me a site for X" or "build an app for Y". It asks option-based questions to pin down exactly what is being built, picks one of ten reference-derived visual directions, builds with squircles and a single icon set (never emoji, never pink/purple/glitch, never status dots or monospace labels, never italic text), then audits and auto-fixes AI slop before handoff.
---

# Design 101

Design 101 turns a vague request ("a cinema app") into a specific, finished, premium interface in one pass. It is built from 38 hand-picked designer posts (36 on X, 2 Instagram reels) (`references/sources.md`) and deep research on what makes UI look AI-generated (`references/anti-slop.md`).

Every build has three jobs:
1. **Ask precisely**: options, not vague questions (`references/intake.md`).
2. **Design from the references**: one of ten directions, built with crafted components (`references/directions.md`, `references/components.md`, `references/imagery.md`).
3. **Kill the slop**: audit, auto-fix and re-audit until clean (`references/anti-slop.md`, `scripts/slop_check.py`).

---

## The five hard rules (never break, no exceptions)

1. **Icons, never emoji.** Use one icon set (Lucide at stroke 1.5 by default) for every glyph: buttons, bullets, nav, features, toasts, empty states, ratings, checks, flags. Not one emoji anywhere in the UI.
2. **Squircles, never rounded rectangles.** Every rounded box (card, button, input, tile, image, modal, sheet, icon tile) uses continuous superellipse corners. On the web that means `assets/squircle.css` + `assets/squircle.js`; for SwiftUI, React Native, Flutter, Compose and Figma, see the table in `components.md` §2. Pills, circles and sharp 0–2px corners are fine. Nested corners are **concentric**: inner radius = outer − border − padding, never below outer ÷ 2 (`components.md` §2).
3. **No pink, no purple, no glitch.** No violet, indigo, lavender, magenta, fuchsia, pink or rose as a brand, accent, gradient or glow color (OKLCH hue 272°–10°). No RGB-split, chromatic aberration, holographic or iridescent foil, or neon cyan + magenta. The only exception is a real third-party logo shown as itself.
4. **No status dots, no monospace labels.** Never put a small colored dot in front of a label, eyebrow or status ("● NEXT UP · TONIGHT", "• Live", "● Running"). Never set labels, eyebrows, nav, buttons, captions or headlines in a monospace or pixel font, and no tiny tracked-out caps kickers. Use a sentence-case label in the UI font, a status pill with text or an icon, or nothing. Mono is allowed only for real code and keyboard shortcuts, or when the user explicitly asks for a monospace, pixel or terminal look.
5. **No italics, ever, unless the user asks.** All text is upright (roman). Never set a word, phrase, headline, quote, testimonial, caption, brand name or label in italic or oblique, and never use the "one italic serif word inside a sans headline" trick. That applies to serif italics most of all. Don't load italic font styles (no `ital` axis in the font URL), don't write `font-style: italic`, Tailwind `italic`, `<i>` or `<em>` around text, SwiftUI `.italic()`, `FontStyle.italic`, or `fontStyle: 'italic'`. If something needs emphasis, use weight, size, color tone, a font switch for a whole line, or a physical treatment (ink ellipse, highlighter strip, label chip), with the word still upright. If you use `<em>`/`<cite>` for semantics, reset them with `em, i, cite, dfn, var, address { font-style: normal; }`. Italic is allowed only when the user explicitly asks for it.

These five rules override everything else, including the user's references, the direction and any library defaults. If the user explicitly asks for one of these, say once that Design 101 avoids it and offer the closest allowed option. If they insist, do what they ask; it's their product.

---

## Workflow

### Step 1: Intake (read `references/intake.md`)
Find out **exactly** what is being built with option-based questions. Use the `AskUserQuestion` tool when available (2–4 options each, recommended option first, at most 4 questions per round, at most 3 rounds). Skip anything the request already answers. **Always end with the personal question:** "Anything else that would make this feel like yours?"

If the user says "just build it" or "you decide", take the recommended options, state them in one line, and go.

### Step 2: Brief
Write the brief in the format at the end of `intake.md`: product, audience, core action, direction, accent, type pairing, signature element, content approach, and the page or screen list. Show it to the user in 4–8 lines, then continue without waiting unless something is truly ambiguous.

### Step 3: Plan (in your head or a scratch note, not shown at length)
Read `references/directions.md` for the chosen direction. **Then look at the actual references.** Open `assets/refs/<NN>-*.jpg` for every post in the direction's "Seen in" line (Read each image; there are 2–9 per direction). Note what makes them good: how much of the first viewport the art takes, the type scale, the restraint, the details. Your first viewport has to hold up next to them. **Take composition, atmosphere, scale and craft from the references, never what the hard rules ban.** Some references use mono or pixel type, status dots, purple or italic serif words; translate those parts (for example pixel caps become a condensed display grotesk, and an italic serif word becomes the same word upright, or a whole line in the serif). Then decide:
- **Tokens**: copy the direction's palette and type exactly. Define CSS custom properties.
- **Signature element**: ONE memorable thing (from intake or the direction's signature moves). Everything else stays quiet.
- **Section or screen list**: for each, a different layout skeleton (never three sections with the same structure). For websites, 4–7 sections ordered by the product's argument, not the template order. For apps, the first screen is the usable tool.
- **Copy**: write all copy now, specific to this product, in the reference voice (`anti-slop.md` §3). No placeholder text, ever.
- **Hero composition**: for websites, the ONE dominant visual and how it fills the first viewport. It must take at least ~50% of the fold (60% in Ember Signal), and the headline sits ON or IN it, not beside a thin strip of art (see "The taste" #1). For app screens: each screen's one dominant element.
- **Imagery**: decide each image's source (`references/imagery.md`): user asset, procedural art, verified photo, typographic stand-in, or a marked slot.
- **States**: list the loading, empty and error states for every data view.

Look up details in `references/reference-notes.md` (unabridged observations of every post) when a direction needs more texture.

### Step 4: Build
- **Stack**: match the user's project if there is one (read it first). Otherwise produce a single self-contained `index.html` (HTML + CSS + small vanilla JS) for sites, or the platform they named (SwiftUI, React Native, React/Next, Flutter).
- **Copy `assets/squircle.css` and `assets/squircle.js` into the project** (or inline them) and use `class="sq"` with `--sq-r` on every rounded box.
- **Fonts**: pick from the type menu in `directions.md` and load from Google Fonts or Fontshare, upright styles only (no italic axis). For any other source, `curl -sI` the font URL and confirm a 200 first; otherwise pick another face. Never fall back to Inter alone.
- **Icons**: Lucide (CDN, `lucide-react`, or inline SVG), one stroke width, `currentColor`. Brand logos from Simple Icons.
- **Components**: build from `references/components.md` recipes, re-tokened.
- **Responsive**: design for 1440 and 390 widths explicitly. Use fluid type with `clamp()`, and stack layouts for mobile, including tuned hero and image crops. Every nav needs a mobile pattern (`components.md` §5).
- **States are addressable**: the page reads `?state=<name>` (loading, empty, error, pending, signature…) and renders that state on load, with `data-state-anchor` on the top of the relevant region (its heading or panel). The audit uses this to screenshot them.
- **Content realism**: realistic but invented. Real public works are fine (film titles, books, cities, streets), but never real private people, and never imply a real organization endorses, hosts or takes part. Phone numbers come from reserved fictional ranges (UK `0161 496 0xxx`, `020 7946 0xxx`, `07700 900xxx`; US `555-01xx`). Emails use the brand's own domain.
- **Accessibility**: semantic landmarks, one `h1`, ordered headings, real buttons and links, AA contrast, `:focus-visible` rings, 44px targets, alt text, `prefers-reduced-motion`.
- **Motion**: one orchestrated entrance at most, interaction motion with `cubic-bezier(0.22,1,0.36,1)`, transform and opacity only.
- **Meta**: `<title>`, meta description, an SVG favicon (the brand mark).

### Step 5: Audit and auto-fix (mandatory; never skip)
1. Run the linter on the output:
   ```bash
   python3 <this-skill-dir>/scripts/slop_check.py <output-path>
   ```
   **Fix every ERROR and WARN in the code**, then re-run until it prints `clean`. A hit may be marked `slop-ok: <reason>` only when it's a genuine exception (for example a real Instagram logo gradient).
2. **Screenshot and look** (Playwright is usually available):
   ```bash
   node <this-skill-dir>/scripts/shoot.js <path/to/index.html> <out-dir> --states=loading,empty,error,signature
   ```
   It saves the first viewport and the full page at 1440 and 390, one shot per state, and it warns about horizontal overflow and console errors. Read the fold screenshots **next to the reference images you opened in Step 3**, then go through the visual checklist in `anti-slop.md` §4b, all 18 checks. Fix and re-shoot until every check passes. The linter only sees code. Re-read all copy yourself, including copy that lives in JS data.
3. **Remove one accessory.** Delete the weakest decorative element. If the page improves, repeat.

Never hand off with known failures. Never just list problems for the user. Fix them.

### Step 6: Handoff
Keep it short. Say:
- what was built and where (file paths);
- the direction, the accent and the signature element, in one line each;
- which images are procedural, which are photos (with sources) and which are slots waiting for the user's assets;
- that the slop audit passed.

Then offer two or three concrete next steps ("add the seat-picker screen", "swap in your real logo", "make the dark variant").

---

## The taste, in short

What the 38 references share. Hold every decision against this list.

1. **One dominant idea per view.** A hero is built around ONE thing: a painted scene, a landscape holding the product, an ember void, giant display type, a toy, a single 3D object. That thing fills most of the first viewport and the headline lives inside it. Never a centered headline floating over nothing, and never big type beside a thin decorative strip. A careful, specific page that is mostly empty black or white with type is "clean", not "designed". On app screens the same rule applies per screen: each screen has one dominant element (the giant balance, the single 3D object, the map, the timer ring).
2. **Show the real product.** Dense, plausible, domain-specific UI (real labels, irregular numbers, statuses) layered into the scene, not a fake dashboard on a gradient.
3. **Restraint in color.** A neutral UI, one accent, and color coming from content (photos, logos, avatars, one status hue). Monochrome iOS screens with a single black pill CTA are the baseline.
4. **Big type contrast.** A huge headline (light serif, tight grotesk, or heavy caps, depending on the direction) against small, quiet gray body text. Units and decimals are smaller than numbers. Section labels are small and gray, never shouting.
5. **Crafted micro-details.** Tick meters, dashed icon rings, dot-row progress, hatched bars, middot meta lines, key–value sheets, hairline-grouped lists, split arrow CTAs, gutter lines with crosshairs, squircle icon tiles. These details are the difference between designed and generated.
6. **Human, specific microcopy.** "Maya has it already." "7 times you've opened it today." "Umbrella open. You're dry." "Talk to us about your fleet." Every string is written for this product.
7. **Atmosphere through texture, not decoration.** Film grain, motion blur, dither, ASCII fields, painterly streaks, daylight shadows. Never blobs, orbs, aurora or meshes.
8. **Less.** Remove the redundant indicator, the second explanation, the extra badge. "Good design is knowing what to remove."

---

## Reference files

| File | Read when |
|---|---|
| `references/intake.md` | Always, at step 1. It has the question rounds and the domain table (cinema, food, fintech, travel…). |
| `references/directions.md` | Always, at step 3. It has the 10 directions with exact palettes, type, layout, signature moves and post numbers. |
| `references/anti-slop.md` | Always, before writing copy and at step 5. It has the hard bans, the crafted conditional patterns, the banned copy and the audit. |
| `references/components.md` | While building. Squircle per platform, icons, buttons, nav, headline treatments, cards, micro-viz, mobile and app-shell patterns, agent UI, footers, motion, states. |
| `references/imagery.md` | Whenever the design needs images or art. It covers sourcing order, photo treatments and procedural art recipes. |
| `references/reference-notes.md` | When you need more detail on a specific reference post or direction. |
| `references/sources.md` | To cite or revisit the original posts. |
| `assets/refs/*.jpg` | One contact sheet per reference post (numbered like `sources.md`). Look at the ones for your direction at step 3 and step 5. |
| `assets/squircle.css`, `assets/squircle.js` | Copy into every web build. |
| `scripts/slop_check.py` | Run at step 5, every time. |
| `scripts/shoot.js` | Screenshots for step 5: fold, full page and states at desktop and mobile. |
