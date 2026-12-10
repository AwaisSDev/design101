# Directions

These are the ten visual directions taken from the reference posts (`references/sources.md` lists them). Each build uses **exactly one** direction. You may borrow one *technique* from a second direction, but never its palette.

Every direction lists:
- **Use for**: the products it fits.
- **Palette**: exact tokens. Use them as written. Do not "adjust to taste".
- **Type**: font pairing, Google Fonts or Fontshare names.
- **Layout**: how the page or screen is put together.
- **Signature moves**: the details that make it read as designed. Use at least three. Where a listed move doesn't fit the product (a prompt box on a cinema site), invent the equivalent from the product's own world (a projector beam, a seat map, a ticket stub).
- **Never**: what breaks this direction.
- **Seen in**: post numbers from `sources.md`.

Global rules sit on top of every direction: squircles, icons not emoji, no pink or purple. See SKILL.md.

## Type menu (avoid convergence)

The font names in each direction are **examples of the role**, not a fixed pick. Models converge on the same few faces: Inter, Geist, Space Grotesk, Instrument Serif, Fraunces, DM Sans. Doing that makes every build look alike.

For each build:
- Pick the role from the direction ("light text serif", "tight grotesk", "heavy caps").
- Pick the face from this menu.
- Write down one reason tied to the product (era, material, voice).
- Never reuse the exact pairing from your previous build.

- **Grotesk / UI sans:** Hanken Grotesk, Schibsted Grotesk, Onest, Figtree, Manrope, Albert Sans, Familjen Grotesk, Instrument Sans, Host Grotesk, Funnel Sans, Gantari, Public Sans, Geist (sparingly), General Sans / Switzer / Supreme (Fontshare)
- **Display sans:** Funnel Display, Bricolage Grotesque, Archivo (wide/expanded axes), Anton (caps only), Big Shoulders Display, Unbounded (sparingly), Familjen Grotesk 700
- **Text and display serif:** Newsreader, Source Serif 4, Libre Caslon Text and Display, Literata, Spectral, Crimson Pro, Young Serif, Gloock, EB Garamond, Cormorant Garamond, Bodoni Moda (fashion and luxury), Instrument Serif (sparingly). Load upright styles only: Design 101 never sets italic text (hard rule 5)
- **Mono (opt-in only):** JetBrains Mono, IBM Plex Mono, Martian Mono, Fragment Mono, Commit Mono, Spline Sans Mono. Use only when the user explicitly asks for a monospace / terminal / technical type look, or for real code blocks and keyboard shortcuts.
- **Pixel / bitmap (opt-in only, same rule):** Pixelify Sans, Silkscreen, VT323, Jersey 10, Micro 5, Departure Mono (self-hosted)
- **Native iOS:** SF Pro / SF Pro Rounded / New York (system). This is the right choice for real iOS apps.

Never: Space Grotesk, Syne, Clash Display, Cabinet Grotesk, Outfit, Poppins, Montserrat, or Inter as the only family.

---

## 1. Quiet Utility

The calm, monochrome iOS and fintech look. All the color comes from content (brand logos, avatars, one status hue). The craft is in spacing, hierarchy and microcopy.

**Use for:** mobile apps (iOS first), fintech flows, onboarding, settings, utility apps, single-task tools, any product where trust and clarity matter more than spectacle.

**Palette**
```
--bg:            #F5F5F5   /* screen background (or #F6F6F4 warm) */
--surface:       #FFFFFF   /* grouped cards */
--surface-2:     #F2F2F2   /* search fields, secondary buttons, inner panels */
--ink:           #0A0A0A   /* text + primary button fill */
--ink-2:         #6B6B6B   /* secondary text */
--ink-3:         #A3A3A3   /* tertiary, placeholders, inactive ticks */
--hairline:      #ECECEC   /* row separators */
--positive:      #1F9D55   /* "No fee", "+$25.00", check states */
--negative:      #D93A2B
--accent:        #2958FE   /* default: used on ONE hero card or the signature only; everything else ink */
--coin:          #F2A516   /* not a UI accent: only as the color of a success OBJECT (a coin, a medal) */
```
Avatar pastels (initials avatars only): bg `#E6F0FF`/text `#2B5BB8`, bg `#E3F5EA`/`#23804A`, bg `#FFF1D6`/`#9B5A0E`, bg `#E5F6F6`/`#1F7A7A`, bg `#FDEBDD`/`#A2501C`.

**Type**
- System: `-apple-system, "SF Pro Text", "SF Pro Display"` for real iOS targets. Web: `"Geist"`, `"Manrope"` or `"Hanken Grotesk"`.
- Title 20–22/600, body 15–17/400, secondary 13–15/400 `--ink-2`, section labels 13/500 `--ink-2`.
- One family across weights is correct here (an iOS-like system look): a single non-Inter face from the type menu passes the font rule.
- Big numbers: 40–56px/600, tracking −0.02em. Units and decimals are smaller and lighter (`46` big, `min` at 60% size in `--ink-3`; `31:20` with `:20` in `--ink-3`).

**Layout**
- 16–20px screen padding. One column. Sections are labelled with small gray words, not big headers.
- Lists live inside ONE white grouped card with hairline separators. Never a separate card per row.
- Header pattern: back chevron in a 36–44px light-gray circle on the left, a centered title or a thin progress bar, and a `···` circle on the right.
- The primary action is a full-width **black pill** (52–56px tall) pinned to the bottom. The list fades out under it with a white gradient.
- Secondary action: a light-gray pill (`--surface-2`) with black text, or a plain text link under the primary ("End early", "Open for 5 min · wait 10s").

**Signature moves**
- **Tick meters**: progress drawn as vertical ticks. Filled ticks in ink or white, the rest in `--ink-3` at 40%. Use them for screen time left, allocation and uptime. Circular version: a tick ring around a timer.
- **Dashed icon rings**: list-row icons sit inside a 40px circle with a 1.5px *dashed* stroke in the category hue.
- **Single-indicator selection**: a selected row shows one black filled circle holding its rank number (1, 2, 3). Unselected rows show one thin gray ring. Never a checkbox plus a badge.
- **Microcopy with middots**: "No fee · Arrives in seconds", "6 apps · Work hours", "Until 5:00 pm · Work hours".
- **Human outcome copy**: "£120.00 sent / Maya has it already"; "Instagram is paused / 7 times you've opened it today".
- **Hold-to-confirm** for destructive or emergency actions: the row fills from left to right with a tinted progress, and "Keep holding" appears right-aligned.
- **Key–value review sheet**: a bottom sheet with a grabber and an X in a gray circle. Rows put a gray label on the left and a black value on the right, with hairlines between them.
- **Typographic pickers**: replace forms with huge type (32–64px) on a perspective wheel. Neighbouring items blur and fade with distance. Show computed feedback below ("26 years old").
- **Header art for onboarding**: a small cluster of 2–3 tilted icon tiles (squircles with a soft shadow) plus a tiny diagram (for example `① → ③`).
- **Floating tab bar**: a white pill holding an active chip (icon plus label) and bare inactive icons. The FAB is a separate black circle.

**Never:** colored section backgrounds, gradients on buttons, more than one accent, emoji, uppercase buttons, icons inside every list row of a settings list when text alone is clearer.

**Seen in:** 01, 02, 04, 13, 14, 17, 30, 33, 36 (sidebars).

---

## 2. Painted Horizon

One large painted or illustrated scene fills the whole hero, with film grain on top. The copy is quiet and emotional. It feels like a calm poster.

**Use for:** consumer apps, travel, hospitality, wellbeing, calm productivity, creator tools, "quiet" SaaS, brand sites that sell a feeling.

**Palette:** taken from the painting. Pick one scene per site.
```
Cerulean day:  sky #1E8FE0 → #59B4F0, grass #3E8E3A / #7CC04A, ink-on-art #FFFFFF, CTA #2A5BD7
Night field:   #052647 → #0E3A66 → #1C5A8A, stars #FFFFFF @60%, CTA #F8C24E (warm yellow) with ink #1A1406
Sunset coast:  #2F4F8F → #E9733A → #F6B04A, sea #5E86B8, CTA #161616 (black pill) + white text
Mist forest:   #DCE6EC → #C9D7DF, pines #2F5A35, ink #2B2F33, CTA #2B2B2B with subtle bevel
Oil streak:    sage #9DB98A, butter #E8D98A, sky #B9D3EC, paper #F6F4EE, ink #1F2430
```

**Type**
- Headline: a text serif at regular weight (`"Newsreader"`, `"Instrument Serif"`, `"Source Serif 4"`, `"Libre Caslon Text"`), 56–88px, tracking −0.02em. Or a clean grotesk at 400–500 (`"Hanken Grotesk"`, `"Geist"`). Never bold-black.
- Emphasis: none by default. If one word must carry the meaning, keep it upright in the headline face and circle it with a hand-drawn ink ellipse (SVG path, stroke 3px, the CTA color). Never italic.
- Body: grotesk 18–20px, white at 85% on the art, or `--ink-2` on paper.

**Layout**
- The hero is 100svh. The headline is centered or bottom-left, and the art does the work.
- **Split CTA**: a pill button ("Get started") with a *separate* circle button holding `↗` next to it, same color, 6–8px gap.
- Nav: logo left, and a white pill CTA with a white circle hamburger on the right. Or three separate translucent pills (logo | links with an active tab | CTA).
- Customer logos sit in white at the bottom of the art, not in their own band.
- Below the hero, switch to paper (`#F6F4EE`) and keep the illustration language in the section art.

**Signature moves**
- Film grain over everything: an SVG `feTurbulence` overlay at 6–10% opacity (`references/imagery.md`).
- A small human figure in the scene (a person sitting, two people walking) gives scale and loneliness.
- Calm verbs in the copy: "Build quietly.", "Find your quiet coast", "moments that actually let you breathe".
- Two-line, two-sentence headlines: "Build quietly. / Launch beautifully."
- The hero headline can switch font between lines: line 1 in light sans `--ink` at 70%, line 2 in serif full white ("Make room for more / *meaningful work.*").

**Never:** stock photos of people pointing at laptops, 3D blobs, a second illustration style on the same page, dark overlays that kill the art (use local text shadows or position text in the sky instead).

**Seen in:** 03, 21, 26, 29 (True Metrics, Zuno), 08 (after), 24 (mountain sunset), 38 (Merid: muted highland photo, serif, gooey preloader → circle reveal).

---

## 3. Landscape + Product

Real landscape photography (sky, hills, sea, ruins) is the canvas, and **the real product UI is layered into the scene**. Foreground parts of the photo overlap the UI, which creates depth.

**Use for:** B2B SaaS, AI agents and automation, CRM, analytics, meeting tools. Any product with a real dashboard to show.

**Palette**
```
Sky blue:     #2F7BD9 → #8EC3F2 (photo), UI surface #FFFFFF, ink #0E1116, ink-2 #5B6472
Mediterranean:#0D3F8F sea, #E8E2D6 stone, ink-on-photo #FFFFFF
Hills:        cobalt sky #2346D8 → grass #4CAF3A / #9BD35A
Accent:       pick ONE: #FF5A1F (signal orange), #22C55E (green), #1E5BD8 (cobalt), #111111 (black)
Section paper:#FAFAF8 / #F4F4F2
```

**Type**
- Headline: a light serif (`"Newsreader"` 300–400, `"Instrument Serif"`, `"Cormorant Garamond"` 500 for very large sizes) or a thin grotesk (`"Geist"` 300, `"Hanken Grotesk"` 300). 56–80px, centered, white on the photo.
- The second line of a section headline goes muted: "How veridical agents / *handle complex tasks*" with line 2 in `#7A8DB3` or `--ink-2`.
- UI text inside mockups: 12–13px grotesk. Numbers and IDs in the grotesk with `tabular-nums`.

**Layout**
- Hero: headline → one-line sub → a white pill CTA plus an optional rating ("★ 4.8 from 600+ reviews"). Logos in white on the photo.
- The product dashboard starts at roughly 70% of the viewport and **sinks into the landscape**: hills, cliffs or foliage cut out of the photo sit IN FRONT of the UI's bottom or side edge.
- Following sections: white/paper, left headline + right short paragraph ("Automation for every department" | "Opero helps coordinate…"), then cards that reuse the same photo crop as their background with a white UI card inset.

**Signature moves**
- **Cut-out overlap**: a figure, cliff, tree or hill rendered on a layer above the dashboard (a second PNG or a CSS mask on the same photo).
- **Crafted KPI micro-viz** in the mockup: a radial tick gauge, a mirrored waveform bar chart (gray, with the active segment black), a linear tick meter with a `▲` marker. No stock area charts.
- **Agent tree diagram**: a logo node, connector lines, status cards ("Project Phoenix · Active · 1 of 4 Completed"), and floating check pills ("✓ Verified 90 code snippets"). Draw the check with an icon, never an emoji.
- **Persona tabs over 3 cards** where the selected (middle) card turns black.
- Section intros are a plain heading plus a short paragraph. No eyebrow chip, marker or caps label above it.

**Never:** a floating dashboard on a flat purple gradient, laptop mockups on gradients, fake lorem dashboards. Data must be plausible and domain-specific.

**Seen in:** 06 (Native), 16, 22, 25, 28 (Qredible), 24 (Native composer).

---

## 4. Ember Signal

Near-black with one warm light source: an ember, a dune, an eclipse. A big confident display face, ASCII or photographic atmosphere, grain. Technical and cinematic.

**Use for:** developer tools, AI infrastructure, agents, security, data platforms, fintech infrastructure, gaming-adjacent, night-time or cinema products.

**Palette**
```
--bg:        #0B0B0B   (or #101010)
--bg-2:      #161616   cards
--line:      #262626   1px borders
--ink:       #F2F2F0
--ink-2:     #9A9A96
--ember-1:   #F15606   primary orange
--ember-2:   #D04E1C   burnt sand
--ember-3:   #980901   deep red edge of glow
--sky-teal:  #253D3F   (dusk sky top, only in photography)
--sand:      #F6B04A   highlight on dunes
```
The glow is radial: a black center → `--ember-3` → `--ember-1` → a soft halo. Or a photographed dune with the sun on one flank.

**Type**
- Display: a tight, confident grotesk (`"Funnel Display"`, `"Familjen Grotesk"`, `"Schibsted Grotesk"` 600, `"Big Shoulders Display"` for condensed caps) or a sharp serif (`"Gloock"`, `"Bodoni Moda"`, `"Libre Caslon Display"`). 64–120px. Tracking: −0.03em for regular-width faces; condensed caps (Big Shoulders) −0.01em to 0. Pixel or mono display (as in the Dune reference) is **opt-in only**: use it only if the user explicitly asks for a pixel or monospace look.
- Body: a grotesk 17–20px `--ink-2` (`"Geist"`, `"Hanken Grotesk"`).
- Labels and buttons: the grotesk, 14px/500, sentence case. No monospace, no tracked caps.

**Layout**
- **The light source is the hero.** The first viewport is mostly the atmosphere: a full-bleed dusk photo (dune, city at night, cinema projector beam), a radial ember void, or a big glowing ASCII field. It fills at least 60% of the fold and lights the headline. A thin decorative strip of texture above black space is NOT this direction.
- Headline bottom-left with huge empty atmosphere above it. Or centered over a radial "void".
- The nav is a dark segmented block: logo in its own boxed tile, links in a joined bar with the active tab lighter (`#2A2A2A`).
- **Square-cornered buttons** (radius 0–2px) in `#2B2B2B` with white text, or a white square with black text.
- The ruled cell row: a full-width row of equal **cells divided by 1px vertical lines** along the bottom of the hero. Fill it with real navigation content (days of the week, categories, live stats). It holds customer logos only if the user supplied them.
- Dark bento: cards on `--bg-2` with a `--line` border. Each card holds an icon square, a title, a gray description, and a REAL mini interface: rule chains ("When balance over $250k → Then Priya approves → Finally treasury sweep"), code with an event log (`200 payout.created`), a radial tick gauge "100M+", an orange line chart.

**Signature moves**
- An ASCII or character field as texture (`#@S08X+=-:.`) shaded into the glow. Use a canvas or a pre-rendered `<pre>`.
- A real prompt box as the hero object (`references/components.md` → Agent composer), with a tray under it showing app icons and "Connect your apps to do more".
- A logo wall of frosted translucent tiles sitting on the glow.
- One orange "lit" key or element in an otherwise gray isometric object.
- A giant footer wordmark bleeding off the bottom. Status, if needed, is a plain line with a check icon ("All systems operational"), never a colored dot.

**Never:** neon cyan + magenta, glitch RGB split, purple glow, rounded bubbly buttons, more than one hot color.

**Seen in:** 05 (dark onboardings), 07/29 (Dune), 18 (Meridian dark bento), 19 (moon, Baked), 34 (NIXUS). Dune and NIXUS use pixel or mono type: take their atmosphere and layout, and set the type per this spec.

---

## 5. Night Blue

Deep navy into electric cobalt, like dawn or a planet's horizon. Luminous and premium, with a serif or a tight grotesk.

**Use for:** AI products, security, analytics, sleep and wellbeing, weather, finance, "calm power" brands.

**Palette**
```
--navy-0:   #050B24   top / page
--navy-1:   #0A0F2C
--cobalt:   #0B3FD9 → #0A66FF
--cyan:     #22BFFF → #9ADCFF
--white:    #FFFFFF
--ink-mute: #8EA2C8   (muted line 1 of a headline)
--cta-warm: #F8C24E   (yellow pill) OR white pill with black text
Royal (light variant): bg #1F4FE0, dissolves to #FFFFFF via a pixel dither
```

**Type**
- `"Instrument Serif"` / `"Newsreader"` for the emotional line. `"Geist"` / `"Inter Tight"` 500 at tracking −0.04em for tight grotesk headlines (72–120px).
- Small annotations in the grotesk, 14px ("About", "Cryptographically signed") with an arrow icon.

**Layout**
- A vertical gradient sky from `--navy-0` at the top to cyan/white at the bottom, so logos land on the light end. Or a giant soft horizon arc of light behind a centered headline.
- Nav variant: an "About" text link with an arrow icon on the left, a wide-letter wordmark centered, a white **square** button on the right.
- A small side annotation pinned to the right edge with a thin vertical rule.

**Signature moves**
- **Tonal word fill**: headline words run from saturated cobalt to white along the light direction. Allowed ONLY as a single-hue tonal sweep that follows the scene's light. Never rainbow, never purple.
- **Pixel dither dissolve**: a blue sky breaks into square pixels that thin out into white. Put a tiny illustrated object on the "sea" (a sailboat, an umbrella person).
- A playful interactive signature tied to the product (rain falls, a tiny umbrella follows the cursor, status line "Umbrella open. You're dry.").
- A warm yellow CTA as the only warm color on the page.

**Never:** indigo `#6366F1`, violet glow, purple-to-blue gradients, starfield clip art with lens flares.

**Seen in:** 12 (Drizzle), 19 (Lucen), 20 (designs.here), 21 (Buildly), 29 (Zuno).

---

## 6. Terminal Paper (opt-in only)

**Use this direction only when the user explicitly asks for a monospace, terminal, spec-sheet or technical type look** (picking it in intake, where it is described as "monospace type", counts as asking). Never choose it under "you decide". Its layout ideas (gutters, crosshairs, crop marks, hatch, square buttons) can be borrowed by other directions *without* the mono type.

Editorial and technical. Cream or black paper, monospace caps, visible layout gutters, crosshairs, corner crop marks, square buttons. It feels like a well-set spec sheet.

**Use for:** developer tools, infra, crypto and decentralized systems, B2B tools for technical buyers, pricing pages, docs, data products, agencies.

**Palette**
```
Cream: --bg #F7F3EE, --bg-2 #FFFFFF, --ink #1A1410, --ink-2 #6E655C, --line #E4DDD3, --accent #E8590C (orange)
Paper: --bg #FAF9F5 (very light), --ink #121212, --line #E6E6E1, --accent #FF5A1F
Black: --bg #0A0A0A, --ink #EDEDED, --line #222, --accent #FFFFFF
Ultramarine pricing: #1F2BFF card with white mono text next to a #0A0A0A card
```

**Type**
- Mono for display, nav, labels and buttons (this direction is opt-in, so mono is allowed here): `"JetBrains Mono"`, `"IBM Plex Mono"`, `"Martian Mono"`, `"Commit Mono"`. Uppercase headlines 40–64px, tracking +0.01em.
- Body: `"Geist"` / `"IBM Plex Sans"` 16px `--ink-2`.
- Numbers: mono, tabular, with UPPERCASE mono labels under them (`2200 / TOTAL IDENTITIES`).

**Layout**
- Visible **page gutters**: 1px vertical rules at the container edges running the full page height, with `+` crosshair marks where horizontal section rules cross them.
- **Corner crop marks** (⌐ ¬ L ⅃) around feature columns and pricing blocks instead of boxed borders.
- Nav in a row of bordered cells (logo cell | links | CTA cell), mono 13px, with the active link underlined (2px).
- Square buttons, radius 0–4px, mono label. Flank the main CTA with small accent tick marks `|||  |||`.
- Section indexes in the opt-in mono: `001`, `(01) Why Roava`. No `■` or `●` markers.
- Diagonal-hatch fills (`repeating-linear-gradient(45deg, …)`) in side margins or in empty chart regions.

**Signature moves**
- Numbered step cards `// 001 … // 004` with a line icon at the bottom.
- A code block with filename tabs, a copy button and a language list (JavaScript / CLI / Python).
- A trust strip separated by middots: `256-bit encryption · SOC 2 ready · Cancel anytime` (only if true).
- Pricing: two hard-edged cards (ultramarine + black) with a faint isometric wireframe in the corner, mono caps checklists, and a full-width white square button `START BUILDING »`.
- An ASCII or dot-matrix landscape as the hero art on cream (`references/imagery.md` → ASCII field).

**Never:** rounded bubbly cards, gradients other than the one ultramarine panel, the Space Mono cliché, fake terminal typing animations.

**Seen in:** 06/24 (Native gutters, ASCII mountains), 22 (Xenora, Softox brackets), 23 (Oryn), 34 (NIXUS), 35 (deployment plans).

---

## 7. Classical Collage

Fine art as brand language: marble statues, Renaissance fragments, Roman engravings in monotone cobalt, set against open sky. Serif or retro display type.

**Use for:** CRM, sales, finance, legal, B2B with ambition ("empire", "legion" metaphors), agencies, premium tools that want to feel timeless.

**Palette**
```
Cobalt duotone: image mapped to #1E2BE0 (shadows) → #B5CCFF (highlights) → #FFFFFF
Sky collage:    #3C8DE8 → #BFE0FA, clouds white, art in natural color
Oxblood finance:--bg #E5DFD3 (putty), --deep #2E1512 (chocolate), --accent #7A2E2E, --device #A7B5A0 (sage)
Ink:            #111111, Paper #FFFFFF
```

**Type**
- `"Cormorant Garamond"` 500–600, `"EB Garamond"`, `"Newsreader"` for headlines. Or a retro-grotesk display (`"Space Grotesk"` is banned; use `"Bricolage Grotesque"` 400 condensed or `"Schibsted Grotesk"`) for the engraving direction.
- Small square buttons.

**Layout**
- The hero image IS the hero: an engraving or halftone in duotone that bleeds full-width, with a white display headline over the open part of the image.
- Sky collage: a torn paper hole in the clouds revealing a painting fragment (an eye, a hand).
- Cards reuse the duotone texture as their background with a white UI card inset (`references/components.md` → Inset UI card).

**Signature moves**
- A **duotone image filter** (CSS `filter` + an SVG `feColorMatrix`, or pre-processed) so every image shares one hue.
- A scroll-reveal statement paragraph: one big centered paragraph whose words go from dim (`#6B5B57`) to bright as you scroll. Add an inline icon chip mid-sentence.
- Stats separated by 1px vertical rules: `500+ | 80% | $20B+`.
- "Backed by [Y] Combinator" mini-badge with the orange Y square.

**Never:** clip-art statues with sunglasses (meme style), gold gradients, purple-tinted duotones.

**Seen in:** 22 (Veridical), 28 (Nelson, Synais, Orbit).

---

## 8. Tactile Desk

Light, bright surfaces with real objects placed on them: wallets, clips, clocks, folders, keys. Daylight shadows fall across the page. Glossy, slightly skeuomorphic buttons.

**Use for:** invoicing, billing, personal finance, productivity, wallets, scheduling, consumer fintech, marketplaces.

**Palette**
```
--bg:       #F1F0EE  page,  --panel #FBFAF8
--ink:      #2A241D  warm near-black (brown-black)
--ink-2:    #6F675E
--paper:    lined texture rgba(0,0,0,.035) every 28px
--highlight:#F6B23C  torn-paper / highlighter word
--object accents: wallet #234A32, folder #3E9BEA, clip #C4372B, clock #1B1B1B
--sky panel (alt): #6FB7F5 → #DDEFFC
--mint card (alt): #2EE08A
```

**Type**
- `"Hanken Grotesk"` / `"Geist"` / `"Manrope"` 600, 48–72px, tracking −0.03em, in a warm dark brown-black.
- A light-weight variant (300) with gray/black two-tone lines works too ("Go Wild With / Your Crypto.").

**Layout**
- The hero sits inside an inset panel: a thick white bezel (12–16px) around an inner squircle, with a faint lined-paper or caustic-light texture.
- Objects crop at the panel corners (bottom-left wallet, bottom-right clock + folder).
- Under the panel: a row of three check-badge benefits (filled dark circle with a check icon + label).

**Signature moves**
- **Window-light shadows**: diagonal soft shadow bands across the hero (blurred `linear-gradient` stripes at 4–6% black, rotated −20°).
- **Torn-paper word**: one headline word printed on a torn strip of highlighter-yellow paper, partly peeled.
- **Glossy cream button**: a cream fill, a gold-ish 1px rim, an inner top highlight and a soft drop shadow.
- A dark pill with a big soft shadow (`0 18px 30px -10px rgba(0,0,0,.35)`).
- A card stack on a slab: the white pricing card sits on a colored base that peeks out below with the CTA in it.
- 3D object photography instead of icons in feature cards (padlock, keycard, document).

**Never:** emoji-like 3D icons from stock packs, cartoon clocks, everything glossy. Pick 2–4 objects and make them premium.

**Seen in:** 11 (Apeex), 16 (Roava 3D frame), 23 (Ardent, Nexis), 35 (card on slab).

---

## 9. Playful World

A brand world: mascots, scenes and characters that recur in every section and in the footer. Heavy grotesk caps with one colored punch word. Bento of pastel tiles.

**Use for:** consumer apps, gamified products, logistics or trucker apps, kids and education, community, food delivery, anything that needs warmth and personality.

**Palette** (pick one hero hue plus at most two tile tints)
```
Trucker orange: --hero #FF6A1A, --sun #FFC83D, tiles #FFE6D6 (peach) #FFF3C4 (butter) #DDEBFF (sky)
Crypto jungle:  --sky #5AAEF5, --mint #2EE08A, --ink #0D0D0D, tiles #F4F4F4
Weather pixel:  --cobalt #2F5BEA, --umbrella #FF5A1F, page #FFFFFF
--ink: #111111, page #FFFFFF / #FAFAF7
```
Mascot colors must avoid purple and pink. Use orange, yellow, blue, green, teal.

**Type**
- Heavy caps: `"Archivo Black"`, `"Archivo"` 900 expanded, `"Anton"` (sparingly), `"Bricolage Grotesque"` 800. 48–80px, line-height 0.95. The punch word goes in the hero hue ("YOUR DRIVING DESERVES **CREDIT!**").
- Body: `"Manrope"` / `"Figtree"` 16–18px.

**Layout**
- Hero: caps headline centered, small store buttons, then a scene with a hand holding a phone, a mascot pair, a ribbon swoosh, and a stat card overlapping the phone.
- "Before" section in grayscale pencil sketch vs. "after" in full color.
- Benefits as a bento of pastel tiles. Each tile holds a photo, a mascot or a mini UI.
- The footer is a SCENE (illustrated desert road, meadow) with the logo and links laid on top.

**Signature moves**
- One mascot system (2–4 characters) reused across sections with different expressions.
- Real photography of real users (truckers, travellers) cut out on colored cards with floating UI chips.
- A giant script or rounded wordmark over the footer scene.
- An interactive toy: rain you can get wet in, a draggable character.

**Never:** generic 3D emoji characters, Notion-style doodles copied from libraries, purple blob mascots.

**Seen in:** 05 (light onboardings), 09, 10 (HONK, Unloopa), 11 (monkey), 12 (Drizzle).

---

## 10. Dense Operator

Real application UI: dashboards, sidebars, kanban boards, agent panels. Neutral skin, crafted data viz, domain-real content.

**Use for:** SaaS app screens, admin panels, analytics, CRM, PM tools, finance trackers, AI agent consoles. Use it for the *inside* of any product, whatever direction the marketing site took.

**Palette**
```
--bg:        #FFFFFF   app,   --bg-sunken #F7F7F6 (canvas behind cards)
--rail:      #FAFAFA
--line:      #EDEDEB
--ink:       #111111, --ink-2 #6B6B6B, --ink-3 #9B9B9B
--select:    #F1F1EF   active nav fill
--green:     #16A34A  (+ tint #E8F7EE)
--orange:    #F08C2E  (+ tint #FFF2E2)
--red:       #E5484D  (+ tint #FDECEC)
--blue:      #2F6BFF  (+ tint #EAF0FF)
--primary:   ONE of: #111111 / #16A34A / #2F6BFF
```
Hatched "empty" fill: `repeating-linear-gradient(135deg, #E9E9E7 0 2px, transparent 2px 6px)`.

**Type**
- `"Geist"` / `"Hanken Grotesk"` / `"Onest"` 13–14px UI. KPIs 28–36px/600, tabular.
- Section labels in the grotesk, 12px/500, `--ink-3`, sentence case (`Review`, `Onboarding`, `Audience`).
- Optional: condensed serif numerals for hero KPIs (`"Newsreader"` 500 condensed), as in Verdant.

**Layout**
- Shell: an optional slim icon rail (52px, colored squircle app icons), then a sidebar (240px), then the main area. A right agent panel (320–360px) is optional.
- Top bar: breadcrumb `Insights / Insights & Analytics`, a centered search with a `⌘K` kbd chip, and on the right an outline Export plus one solid primary.
- Page head: title + a one-line gray description. Icon tabs with the active one underlined.
- KPI row: label + `(i)` + a small colored icon badge top-right, the big number, and a delta line `↗ +3 this week` in green.

**Signature moves**
- **Crafted charts**: hatched gray bars with the selected bar solid and labelled by a floating pill (`82% 14/17`); a dashed target line with an end marker; a dot-matrix histogram (stacked squares); a split progress bar (logged/planned/free-hatched); tick meters; dot-row progress (filled, accent-due, hollow-upcoming) with a legend `9 kept · 2 due today · 3 upcoming`.
- **Status pills**: tinted backgrounds with text (and optionally an icon), never a bare dot: Paid, Overdue, Cleared, On Track, In Progress, Deposited, Running, Active, At risk.
- **Nested nav tree** with curved connector lines, right-aligned counts, colored per-item glyphs, and collapsible group chevrons in small boxes.
- **Workspace card** at the bottom of the sidebar (app icon + name + "Pro" badge), or a trial card ("Ends in 7 days · Free" + progress + Upgrade).
- **Agent panel**: greeting ("Good morning, Yasir"), a one-line scope ("You can ask me anything about Fulcrum."), suggestion chips with icons, and an input with a send button.
- **Blurred quick-action menu**: "+" blurs the whole app (backdrop blur 24–32px) and shows 4 tall tiles (icon top-left, two-line verb label bottom-left: "Chase overdue", "Offer a plan", "New invoice", "Ask the agent").
- Kanban budget cards: a caps category label with an icon, a status pill, a title, a big amount, a meta row (date + note), an optional progress, and a dashed "+ Add bill" footer.

**Never:** default Chart.js/Recharts styling, rainbow series colors, lorem ipsum, "John Doe", "$1,234", every card the same height for no reason.

**Seen in:** 15, 22 (Veridical/Softox dashboards), 31, 36.

---

## Choosing a direction

| Product signal | First choice | Second choice |
|---|---|---|
| iOS / mobile utility, fintech flow | 1 Quiet Utility | 10 Dense Operator |
| Calm consumer, travel, wellbeing | 2 Painted Horizon | 3 Landscape + Product |
| B2B SaaS with a real dashboard | 3 Landscape + Product | 10 Dense Operator |
| Dev tool, AI infra, security | 4 Ember Signal | 3 Landscape + Product (6 Terminal Paper only if asked) |
| AI product, premium calm, weather, sleep | 5 Night Blue | 2 Painted Horizon |
| Sales, CRM, finance with gravitas | 7 Classical Collage | 3 Landscape + Product |
| Invoicing, wallet, scheduling | 8 Tactile Desk | 1 Quiet Utility |
| Gamified, community, logistics, kids | 9 Playful World | 8 Tactile Desk |
| App screens / admin | 10 Dense Operator | 1 Quiet Utility |
| Cinema, entertainment, nightlife | 4 Ember Signal | 5 Night Blue |
| Food, restaurant, hospitality | 2 Painted Horizon | 9 Playful World |

When the user picks a direction in intake, that choice wins over this table.
