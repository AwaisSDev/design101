# Anti-slop

Slop is a default nobody chose. A model left alone produces the average of its training data: indigo buttons, Inter, purple gradients, a centered hero with a badge, three icon cards, a stats row, a testimonial wall, three pricing tiers, an FAQ accordion, and a "Ready to get started?" band. Each tell can be survived on its own. Three together read as an unedited AI export.

This file has four parts:
1. **Hard bans.** Never ship these, whatever the context.
2. **Conditional patterns.** Allowed only in the crafted form the references use, within a per-page budget.
3. **Banned copy.** Words, templates and placeholder data.
4. **The audit.** Run it on every build. Fix every failure and re-run until the page is clean.

`scripts/slop_check.py` automates most of section 4. It cannot see a rendered page, so finish the manual checks yourself.

---

## 0. Precedence

1. **The user's five rules win over everything:**
   - icons, never emoji;
   - squircles, never rounded rectangles;
   - no pink, purple or glitch;
   - no status dots, and no monospace labels or type (unless the user asks for it);
   - no italic or oblique text anywhere, serif italics included (unless the user asks for it).
2. **The references do not outrank this file.** A pattern seen in a reference post is not automatically allowed. It is used only if it also passes this audit. When a reference move and an anti-slop rule conflict, **anti-slop wins**, and you find another way to get the reference's effect. The references set the taste: direction, palette, type and craft level. This file is the gate everything passes through.
3. **A swapped default is still a default.** Replacing indigo with emerald, or Inter with Space Grotesk, is not a fix. Every choice must trace back to the chosen direction (`directions.md`) or to the product's own world.
4. **When unsure, cut it.** A page with one fewer flourish is never slop. A page with one too many often is.

---

## 1. Hard bans

### Color
| Banned | Detect | Do instead |
|---|---|---|
| Purple, violet, indigo, magenta or pink as a brand, accent, CTA, glow or gradient color | Hue 250°–345° with saturation >20%: `#6366F1 #4F46E5 #8B5CF6 #7C3AED #A855F7 #EC4899 #D946EF #5E6AD2`; Tailwind `indigo- violet- purple- fuchsia- pink- rose-`; OKLCH hue 270–350 | Take the accent from the direction's palette. The only exception is a real third-party logo (Instagram, Discord, Figma) shown as itself. |
| "Glitch": RGB-split text, chromatic aberration, scanline jitter, neon cyan + magenta, holographic or iridescent foil | `text-shadow` with offset red and blue copies, `mix-blend-mode: screen` color layers, `hue-rotate` animations, `conic-gradient` rainbow | One single-hue light source (ember, horizon, daylight). |
| Purple→blue / purple→pink / indigo→anything gradients | `from-purple-* to-pink-*`, `from-indigo-*`, `linear-gradient(135deg,#667eea,#764ba2)` | Solid color, or a photographic or painted image. |
| Gradient text in rainbow or multiple hues | `background-clip:text` with more than one hue | Solid ink. The only exception is the Night Blue single-hue tonal sweep (`directions.md` §5). |
| Decorative blurred orbs, blobs, aurora, bokeh, meteors, beams, sparkles background | `absolute rounded-full blur-3xl bg-*/30`, `filter: blur(80px+)` on shapes, Aceternity/Magic UI `Aurora`, `Spotlight`, `Meteors`, `BackgroundBeams` | A real image, an ASCII or dither field, film grain, or a plain surface. A radial *light source* that belongs to the scene is allowed (Ember Signal's eclipse, Night Blue's horizon). |
| Colored glow shadows | `box-shadow: 0 0 30px rgba(139,92,246,.5)`, `shadow-[0_0_*]` with a hue | Neutral shadows (`rgba(0,0,0,…)`) or none. |
| Untouched Tailwind/shadcn tokens | `slate-*` everywhere, `text-muted-foreground`, `--radius: 0.5rem`, `bg-card` defaults | Tokens from the direction. Replace Tailwind `colors` instead of extending them. |
| Body text under 4.5:1 contrast | Gray-500 on near-black, pastel text on white | Meet AA. On a color background, use a darker shade of that hue, not gray. |

### Type
| Banned | Do instead |
|---|---|
| Inter, Roboto, Arial, Open Sans, Lato, Montserrat, Poppins as the *only* family | Use the direction's pairing. System SF is allowed for native iOS targets only. |
| Space Grotesk, Syne, Clash Display, Cabinet Grotesk, Outfit (reflex "alternatives") | Use the direction's pairing. |
| Flat hierarchy: adjacent sizes within 1.2×, everything 500–600 | A ratio of at least 1.25 (1.333–1.5 for marketing), a hero 3× body, weight contrast such as 300 vs 700, and small gray labels. |
| Title Case On Every Heading (as default) | Sentence case. Title Case only where a reference shows it on purpose (HONK caps, Terminal Paper caps). |
| `letter-spacing` on body text; all-caps with no added tracking | Display: −0.01 to −0.04em for regular-width faces; condensed caps −0.01em to 0; heavy wide caps 0 to +0.02em. Body 0. No all-caps labels. |
| **Italic or oblique text**: an italic serif word dropped into a sans headline (for example "meaningful" set in italic inside "Make room for meaningful work"), italic subheads, quotes, testimonials, captions, brand names or labels; `font-style: italic`, Tailwind `italic`, `<i>`/`<em>` with browser-default styling; loading a font's italic styles | Upright text only. Emphasis comes from weight, size, color tone, a font switch for a whole line, or a physical treatment around an upright word. Reset semantic tags: `em, i, cite, dfn, var, address { font-style: normal; }`. Only when the user explicitly asks for italics. |
| Typewriter or rotating-word headlines, count-up stats, shimmer "thinking" text | Static words. |
| Emoji anywhere in UI: headings, buttons, bullets, nav, cards, toasts, empty states | An icon from the one chosen icon set (`components.md` → Icons). |
| **Status dots**: a small colored dot before a label, eyebrow or status ("● NEXT UP · TONIGHT", "• Live", "● Running", "● All systems operational"), including the CSS version (a 6–10px circle `::before`) | A sentence-case label with no marker, a status pill with text (and optionally an icon), or nothing. Dots are allowed only when they ARE the data (dot-row progress, dot-matrix charts, avatar presence) or in a direction the user explicitly asked for. |
| **Monospace or pixel type for UI text**: labels, eyebrows, kickers, nav, buttons, captions, meta lines or headlines in Geist Mono, JetBrains Mono, IBM Plex Mono, Space Mono, Pixelify, VT323, etc., and tiny tracked-out ALL-CAPS kickers ("NEXT UP", "USE CASES") | The UI font in sentence case (tabular figures only in aligned columns). Mono only for real code blocks and keyboard shortcuts, or when the user explicitly asks for a monospace, pixel or terminal look (including picking the opt-in Terminal Paper direction). |

### Layout
| Banned | Do instead |
|---|---|
| **The stock hero**: an "✨ New: …" pill, a centered H1, a muted subtitle, two buttons (filled + outline), and a screenshot on a gradient | Pick the direction's hero recipe. It is always built around ONE dominant thing: an image, the product working, giant type, or a toy. |
| **The stock order**: Hero → logos → 3 features → 1-2-3 steps → stats → testimonials → 3 tiers → FAQ → CTA band → 4-column footer | Order sections by the argument. Cut any section that has nothing true to say. Most good pages have 4–7 sections. |
| Three or six identical cards, each with an icon tile on top, a 2–3 word title and one same-length sentence | Features of unequal weight, each with proof (a mini UI, a number, a photo). Icons inline beside titles, or none. |
| Bento with random tile sizes holding an icon plus two lines | Size encodes importance. Every tile carries real media or a real UI fragment. |
| The same `max-w-7xl mx-auto px-8 py-24` on every section | Vary container width by content (full-bleed media, a 60–70ch text column, a wide table). Use tight groups and generous separations. Break the rhythm at least once. |
| **Equal radii on nested boxes** (a 12px button inside a 12px card): the classic AI corner, where the gap swells at the corners | Concentric radius: inner = outer − border − padding, floored at outer ÷ 2 (`components.md` §2). |
| Cards in cards in cards; boxes around content that needs no box | The card test: if removing border, shadow, fill and radius doesn't hurt, remove the card. Exception: deliberate inset patterns from the references (white sheet on a colored slab, inset UI on an image card). |
| Thick colored left or top border on cards (`border-l-4`) | Remove it. Keep it only to encode status or selection (the "How it works" active step in Meridian). |
| `h-screen` heroes that hide everything below | `min-height: 100svh` is allowed when the image is the whole point. Otherwise 80–90svh, with the next section peeking in. |
| An app UI built like a landing page | The first screen is the usable tool (`directions.md` §10). |

### Components
| Banned | Do instead |
|---|---|
| **Rounded rectangles** (`border-radius` on a non-pill box) | **Squircles** (`components.md` → Squircle). Pills (full radius), circles and sharp 0–2px corners are allowed. |
| shadcn shipped as-is: `rounded-lg border bg-card text-card-foreground shadow-sm` | Re-token radius (squircle), color, shadow, type and focus before building. |
| Border + wide diffuse shadow + tinted fill on the same card | Choose: hairline border OR soft elevation OR tonal fill. |
| `hover:scale-105` / `hover:-translate-y-1` on every card; `transition-all` | Hover only on interactive things: a background shift, an underline, `:active` scale 0.98. Transition `transform` and `opacity` only. |
| Sparkles icon or ✨ to mean "AI" | A text label for the action ("Summarize thread", "Ask the agent"). A brand glyph only if the product owns one. |
| Lucide's Zap, Rocket, Shield, Bot, Cpu, Sparkles as filler feature icons | Icons only where they aid recognition. Use one set, one stroke width (1.5). |
| Conic or animated rainbow borders, `BorderBeam`, `ShimmerButton`, cursor spotlight cards | A static 1px border in the palette. |
| Badges on everything ("New", "Pro", "Beta" with no meaning) | A badge only when it is real data (status, plan, count). |
| `outline: none` with no `:focus-visible` replacement | A visible focus ring in the accent or ink, 2px, offset 2px. |
| Touch targets under 44×44px | Pad them. **Exception: dense pickers** (seat maps, calendars, color or size grids, dot ratings) may go down to 24px cells if there is also an equivalent ≥44px path ("Find 2 seats together", a list view, steppers), full keyboard navigation, and visible focus. |

### Motion
| Banned | Do instead |
|---|---|
| Fade-in-up on every section with identical timing | At most ONE orchestrated entrance (a hero sequence). Everything else is static or responds to user action. |
| Floating or pulsing blobs, particles, animated grid backgrounds | Delete them. A signature toy tied to the product is allowed (Drizzle rain). |
| Infinite logo marquees | A static row or cell grid. |
| Bounce or elastic easing on UI; `linear`; animating width, height, top, left or margin | `cubic-bezier(0.22,1,0.36,1)` at 180–320ms; transform and opacity only; `grid-template-rows` for height. |
| No `prefers-reduced-motion` | Wrap every animation. |
| Custom cursors, magnetic buttons, scroll-jacking | Native behavior. |

### Imagery
| Banned | Do instead |
|---|---|
| Glossy 3D blobs, iridescent spheres, chrome shapes, abstract mesh gradients as hero art | A direction-appropriate image (`imagery.md`). |
| Corporate Memphis / Humaaans / floating people illustrations; stock "team at laptop" | A real photo, a painted scene, a mascot system, or nothing. |
| Grid or dot SVG pattern with a radial mask as decoration (`bg-grid-white/[0.02]`) | A pattern only when it means something: blueprint gutters (Terminal Paper), a dot grid behind a canvas tool, the Verdant dot field on paper at ≤6% opacity. |
| Fake dashboards with lorem or "$45,231.89 +20.1% from last month" | A mockup with domain-real labels, irregular numbers, negatives and flat periods. |
| `i.pravatar.cc`, `randomuser.me`, a `User` icon in a circle | Initials avatars in the direction's avatar pastels, or real photos supplied by the user. |
| Hand-coded crude SVG "illustrations" of people or scenes | Real assets, procedural art (ASCII, dither, tick fields), or a clearly marked image slot with an art-direction note. |
| Tilted, perspective-rotated, glowing screenshots | A flat product UI at true scale, layered into the scene. |

### Code and structure
| Banned | Do instead |
|---|---|
| Every section rendered by the same `map(({icon,title,desc}) => <Card/>)` | Sections built for their content. |
| Div soup; no `header/nav/main/section/footer`; skipped heading levels; `<div onClick>`; `href="#"` | Semantic HTML, real anchors, real buttons. |
| Missing states | Loading (layout-matched skeleton), empty (with the next action), error (cause + fix, inline), disabled, pending, long content, offline. |
| Default favicon, no `<title>`, no meta description, `alt="image"` | A real title, description, SVG favicon and descriptive alt text. |

---

## 2. Conditional patterns (the crafted forms)

These are the most common AI tells. Some reference posts use crafted versions of them. That does **not** make them safe. Default to **not** using them. A page may use at most **2** of them, only when the product's content truly calls for it (for example, the user gave real logos, real numbers or a real backer). Each must match the crafted spec exactly. If you cannot justify one in a sentence specific to this product, leave it out.

**Free (never counted):** middot meta lines that carry real facts ("Wim Wenders · 1984 · 147 min"), and a single forward arrow on the primary CTA. **Direction-native patterns don't count against the budget either.** If the chosen direction's spec in `directions.md` defines the pattern as its system (dark + one hot accent in Ember Signal; middot meta lines in Quiet Utility; mono in the opt-in Terminal Paper), it is part of the direction, not an extra. Everything else counts.

| Pattern | Slop form | Crafted form (allowed) |
|---|---|---|
| **One emphasized headline word** | A `text-primary` word, a gradient word, or an italic serif word dropped into a generic sans sentence | The word carries the meaning of the product, stays upright (never italic), and the treatment is physical or typographic: a hand-drawn ink ellipse around it (GrowthOS "trust"); a torn highlighter strip (Ardent "money"); a tilted label chip with an icon (Verdant "Content", "Organic traffic"); a font switch for a whole line, not one word (Zuno). At most once per page. |
| **Eyebrow / tag above the H1** | A pill reading "✨ New: Announcing v2 →", or a dot plus a mono caps kicker | Real information, in sentence case, in the UI font: "Backed by [Y] Combinator", "Used by 1,000+ sales teams" with an avatar stack, "Step 2 of 12" with a ring. Never more than one per page. |
| **Middot meta strings** | "Fast · Secure · Reliable" | Real facts: "No fee · Arrives in seconds", "6 apps · Work hours", "Today, 14:32". |
| **Logo row** | "Trusted by leading companies" + a grayscale marquee of famous logos | Logos the user provides, or none. In a mock or demo, use plausible invented brand names drawn as wordmarks, and say so in the handoff. Style: white on the image, or a ruled cell row. Never a marquee. |
| **Stats row** | "10K+ users · 99.9% uptime · 24/7 support" with count-up | Numbers the user gave, or irregular plausible numbers with context (period, unit, caption): "12 years crafting personal trips", "4.9 average rating from our guests". Separate with dotted or 1px rules. Static. |
| **Glass / backdrop blur** | Glass navs, cards and modals everywhere | One glass element where layering is real: a nav pill over a photo, a KPI card on a painted panel, the quick-action blur. |
| **Three pricing tiers + "Most popular"** | `scale-105`, gradient ring, equal checklists, $9/$29/$99 | Pricing that fits the model. If tiers, use the crafted forms from post 35: the card-on-slab, ultramarine + black hard cards, or the inset-header soft cards, with honest one-line differences. |
| **FAQ** | A generic accordion of 6 questions | Real objections from the domain, in ONE grouped container with hairlines (Meridian), placed where the objection arises. |
| **Section index numbers (01, 02)** | Numbering things that aren't a sequence | Only for real sequences or editorial indexing: `(01) Why Roava` in Terminal Paper or editorial layouts. |
| **Arrows on buttons** | → on every button and link | → or ↗ only on the button that leaves the page or moves forward; the split-arrow-circle CTA from Painted Horizon. |
| **Dark + one hot accent** | `#0B0B0B` + acid green "because modern" | The Ember Signal or Baked-style direction, with a real light source and imagery tied to the product. |
| **Cream + serif** | `#F4F1EA` + serif + terracotta `#D97757` | Only through a named direction (ASCII cream in Terminal Paper, putty + oxblood in Classical Collage). Never terracotta `#D97757`. |
| **Inline icons in body copy** | Icons sprinkled randomly | Brand icons placed inside a sentence where the brand is named ("including [icon] HubSpot, [icon] Slack"), or a single icon chip mid-statement. |

---

## 3. Banned copy

### Words (ban outright in UI copy)
unlock, unleash, elevate, empower, supercharge, turbocharge, revolutionize, revolutionary, transform (as hype), reimagine(d), redefine, harness, leverage, streamline, skyrocket, ignite, level up, next level, future-proof, democratize, seamless(ly), effortless(ly), intuitive, powerful, robust, cutting-edge, state-of-the-art, next-gen, game-changing, game-changer, innovative, world-class, best-in-class, enterprise-grade, blazing-fast, lightning-fast, magical, delightful, unparalleled, unprecedented, comprehensive, holistic, synergy, paradigm, delve, tapestry, testament, realm, embark, foster, underscore, bolster, garner, resonate, ever-evolving, evolving landscape, deep dive, actionable insights, valuable insights, cutting edge, all-in-one, one-stop.

### Templates (ban)
- "Unlock / Harness the power of …"
- "Elevate / Supercharge / Transform your …"
- "Your all-in-one … for …", "Everything you need to …", "All in one place"
- "The AI-powered X for modern Y"
- "Built for X, by X"
- "Not just X, it's Y", "More than just X", "It's not X. It's Y.", "No X. No Y. Just Z."
- "Say goodbye to X", "Meet [Product]" as a hero opener
- "Whether you're a X, Y, or Z…"
- "In today's fast-paced / digital world…", "In an era of…"
- "Stop X. Start Y."
- "X, reimagined", "X made simple", "The future of X is here"
- "Build faster. Ship smarter.", "Work smarter, not harder", any stacked triad ("Fast. Simple. Secure.")
- "Take your X to the next level", "Designed with you in mind", "We're on a mission to…"
- "Trusted by leading companies", "Join thousands of happy customers", "Loved by teams worldwide"
- "Ready to get started?", "Ready to transform your X?"
- "Seamless integration", "Lightning-fast performance", "Enterprise-grade security", "Real-time analytics" as feature titles

### Generic labels (ban as button text)
Get Started (alone, with no object), Learn More, Click here, Submit, OK, Sign Up Now, Start Free Trial →.
Use verb + object: "Plan my trip", "Talk to us about your fleet", "Book a seat", "Send £120.00", "Start focus", "Add 10 min", "Back to work".
"Book a demo" is fine for B2B. "Get started" is fine only when the next screen literally starts setup, and only once per page.

### Placeholder data (ban)
Lorem ipsum; John/Jane Doe/Smith, Sarah Chen, Alex Rivera, Marcus Chen, Elena Vasquez; Acme, Globex, Initech, TechCorp, Nexus, SmartFlow, "Company Inc", "YourBrand"; `example.com`, `(555)`, "123 Main St"; "$45,231.89", "+20.1% from last month"; round fake metrics (10K+, 99.9%, 24/7, 50+ countries) unless the user supplied them; every delta positive; every testimonial five stars.

**Do instead:** names with varied cultural origin and plausible pairing (Maya Reinhardt, Amara Bello, Kenji Sato, Ines Navarro, Ama Mensah, Isaac Ayo, Tomás Ferreira, Priya Raman). Vary them each build and don't reuse this list verbatim. Use irregular numbers (£12,480.50, 273,398, 47.2%), negatives and flat weeks, real-world specifics ("Padella, Friday", "Blue Bottle Coffee $8.50", "Rent of October"), real date formats ("Today, 14:32", "Thu, Nov 12 · 10:30 AM").

### Real-world content
- Real public works and places are fine and add specificity: film titles, books, albums, cities, streets, landmarks.
- Never invent quotes from, or participation by, real people or real organizations. Use invented names for hosts, staff, reviewers and customers.
- Customer logos: only if the user supplies them. Never imply that real companies use the product.
- Phone numbers: reserved fictional ranges only (UK `0161 496 0xxx`, `020 7946 0xxx`, `01632 960xxx`, `07700 900xxx`; US `555-0100`–`555-0199`), or the user's real number. Emails go on the brand's own domain.

### Punctuation and voice
- No em dashes in headlines. At most one per ~300 words of UI copy. Prefer a period, comma, colon or middot.
- Sentence case. Short. Specific nouns and verbs. Cut 30%, then read it again.
- Write like the reference microcopy: "Maya has it already", "You're gonna need a bigger library", "Umbrella open. You're dry.", "Saddling up…", "7 times you've opened it today".
- Cover-the-logo test: if a competitor could paste the line onto their site, rewrite it.

---

## 4. The audit (mandatory on every build)

Run it in this order. **Any failure gets fixed in the code, then the audit runs again.** Never ship with known failures, and never just report them.

### 4a. Automated
```bash
python3 <skill-dir>/scripts/slop_check.py <file-or-dir> [--strict]
```
It flags emoji; banned hues (purple, pink, indigo) in hex, rgb, hsl, oklch and Tailwind classes; glitch effects; gradient text; orbs and blur blobs; colored glows; default fonts; rounded rectangles without squircle treatment; banned words and templates; placeholder data; generic CTAs; em-dash density; `transition-all`; `hover:scale`; italic or oblique text; missing `prefers-reduced-motion`; `outline:none` without `focus-visible`; marquee; lorem. Exit code 0 means clean. Fix everything it reports. Where a hit is a deliberate exception (a real third-party logo color), mark that line with a `slop-ok: <reason>` comment so the reason is on record.

### 4b. Visual (screenshot the page; Playwright is available)
Render at 1440×900 and 390×844 (iPhone) and look. Fail if any of these are true:
1. The first viewport could belong to any company (the identity test).
2. You cannot name the single signature element in one sentence.
3. The hero is a centered H1 + subtitle + two buttons + screenshot with no dominant image, product moment or toy.
4. Three or more sections share the same layout skeleton.
5. Any rounded rectangle is visible (check cards, inputs, images, modals, icon tiles), or nested corners aren't concentric (zoom on a button inside a card: is the gap even around the corner?).
6. Any emoji, any colored status dot before a label, or any monospace/pixel label, eyebrow, nav, button or headline is visible (unless the user asked for mono).
7. Any purple, violet, magenta or pink surface is visible (outside a real third-party logo).
8. The type hierarchy reads flat (squint test: you should see 3–4 clear levels).
9. More than one accent color competes.
10. Spacing is uniform everywhere (no tight groups, no generous breaks).
11. Text overflows, clips or wraps badly at 390px.
12. A data view has no empty, loading or error state.
13. More than 2 conditional patterns are used, or one is used without a product-specific reason.
14. Copy contains a banned word or template (re-read the copy, don't trust the linter alone).
15. Anything looks like it came from a template kit and not from this product's world.
**For app-screen decks** (several phones on a presentation background), "the fold" is the set of phones, and checks 3 and 16 apply per screen: each screen must have one dominant element (the big number, the ring, the object, the map). The phones together should fill most of the fold.
16. **Hero dominance:** the first viewport's main visual covers less than ~50% of the fold (60% for Ember Signal), or sits beside the headline as a strip or decoration instead of holding it. "Mostly empty dark or white + big type" fails unless the type itself is the giant art (Terminal Paper caps, Playful World heavy caps).
17. **Side-by-side test:** put your desktop fold screenshot next to the direction's reference sheets (`assets/refs/`). If it looks plainer, flatter or more generic than them, it fails. Push the dominant idea, scale, texture or detail until it holds up.
18. **Italic test:** any italic or oblique text is visible anywhere (headline word, quote, testimonial, caption, brand name, browser-default `<em>`/`<i>`/`<cite>`), unless the user asked for italics.

### 4c. Remove one accessory
Before handoff, delete the weakest decorative element. If the page gets better, delete another.
