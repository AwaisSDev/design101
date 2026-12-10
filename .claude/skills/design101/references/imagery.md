# Imagery

The references are carried by their imagery: painted scenes, motion-blurred photos, landscapes holding the product, ASCII mountains, pixel rain, ember voids, cobalt engravings. Weak imagery is the fastest way to slop. This file covers **where images come from** and **how to build procedural art in code**.

## 1. Sourcing order

1. **The user's own assets** (photos, product screenshots, illustrations, logo). Always ask for them in intake.
2. **Procedural art** (section 3): ASCII fields, dither, tick-bar art, grain, light sources, oil streaks. It never breaks, it is unique, and it matches the directions.
3. **Photography from Unsplash or Pexels** for landscapes, skies, objects, interiors and architecture. Rules:
   - **No stock people** posing at laptops, pointing at screens or smiling in offices. A small human figure inside a landscape is fine.
   - Art-direct the pick so it matches the direction (dusk dune for Ember, green hills for Landscape, sea cliff for Classical).
   - Use `https://images.unsplash.com/photo-<id>?w=2400&q=80&auto=format&fit=crop`. **Verify every URL returns 200** before using it (`curl -sI <url> | head -1`). Never invent photo IDs.
   - Give every image descriptive `alt`, and lazy-load it below the fold.
4. **An image slot** when none of the above fits: a squircle box at the final aspect ratio, filled with the direction's tone plus grain, holding a visible art-direction note in the code comment, for example `<!-- IMAGE: painted coastal sunset, lighthouse on cliff, wildflowers foreground, 16:9, warm -->`. Tell the user in the handoff. Never ship a gray box with an "Image" label.

**Never:** AI-generated photos of people, food or products presented as real; corporate-Memphis illustration; 3D blobs; abstract gradient meshes; isometric clip-art packs.

### Per-item content imagery (posters, stills, products, menus, rooms)
When the content has its own images you can't use (film posters and stills, real products, a restaurant's dishes), **do not** use random stock photos and **do not** use gray boxes. Choose one approach per build:
- **Typographic stand-ins** (default): each item gets a designed card in the direction's language. Example: the film title set huge in the display face on a tonal field taken from the item's mood (a deep ember for a thriller, a dusk blue for a romance), the year and director in mono, grain on top, and a squircle frame at the true aspect ratio (2:3 posters, 16:9 stills). It reads as intentional art direction and is easy to swap for real assets.
- **Marked slots**: the true aspect ratio, the direction's tone + grain, an HTML comment with the art-direction note, and an `alt` describing the intended image. Say so in the handoff.
- **User assets**: if they provide posters or photos.
Search tools for photos may not be available. Never guess Unsplash IDs; only use URLs you have verified return 200.

## 2. Treatments (apply to photos)

```css
/* Film grain overlay: put on any hero (6–10% opacity) */
.grain::after { content:""; position:absolute; inset:0; pointer-events:none; opacity:.08; mix-blend-mode:overlay;
  background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='160' height='160'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 .9 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>"); }

/* Motion blur look (Lio Studio): pre-blur in the asset when possible; CSS fallback */
.motion-blur { filter: blur(0) url(#hblur); } /* <filter id="hblur"><feGaussianBlur stdDeviation="18 0"/></filter> */

/* Cobalt duotone (Classical Collage / Orbit) */
.duotone { filter: grayscale(1) contrast(1.15) url(#duo); }
/* <filter id="duo"><feColorMatrix type="matrix" values=".33 .33 .33 0 0  .33 .33 .33 0 0  .33 .33 .33 0 0  0 0 0 1 0"/>
     <feComponentTransfer><feFuncR type="table" tableValues="0.118 0.71 1"/><feFuncG type="table" tableValues="0.169 0.8 1"/>
     <feFuncB type="table" tableValues="0.878 1 1"/></feComponentTransfer></filter>   → #1E2BE0 → #B5CCFF → #FFF */

/* Text legibility on photos: local, not a full dark overlay */
.on-photo { text-shadow: 0 1px 24px rgba(0,0,0,.25); }
.photo-scrim-bottom { background: linear-gradient(to top, rgba(0,0,0,.45), transparent 45%); }
```

**Foreground cut-out over UI (Landscape + Product):** stack three layers: `photo-bg` (sky), `product-ui` (z 2), `photo-fg` (z 3). `photo-fg` is the same photo with a mask that keeps only the hill, cliff or foliage. Use a provided PNG cut-out, or `mask-image: linear-gradient(to top, #000 22%, transparent 34%)` for a simple horizon cut. The UI must look as if it sits *behind* the land.

## 3. Procedural art recipes

### 3.1 ASCII field (Terminal Paper, Ember Signal, moon, Native mountains)
Render characters on a canvas from a brightness function. To draw a scene, sample brightness from an image (mountains, trees) or compose it from math (a radial void, ridges).
```js
function asciiField(canvas, { chars = " .:-=+*#%@", cell = 10, color = "#1A1A1A", bg = "transparent", sample }) {
  const dpr = devicePixelRatio || 1, w = canvas.clientWidth, h = canvas.clientHeight;
  canvas.width = w * dpr; canvas.height = h * dpr;
  const ctx = canvas.getContext("2d"); ctx.scale(dpr, dpr);
  ctx.fillStyle = bg; ctx.fillRect(0, 0, w, h);
  ctx.font = `${cell * 1.1}px ui-monospace, monospace`; ctx.textBaseline = "top"; // art, not UI text: rule 4 doesn't apply to drawn characters
  for (let y = 0; y < h; y += cell) for (let x = 0; x < w; x += cell * 0.62) {
    const v = sample(x / w, y / h); if (v <= 0.02) continue;          // v in 0..1
    ctx.fillStyle = typeof color === "function" ? color(x / w, y / h, v) : color;
    ctx.fillText(chars[Math.min(chars.length - 1, (v * chars.length) | 0)], x, y);
  }
}
// Eclipse void (moon): bright ring, dark center
const ring = (u, v) => { const d = Math.hypot(u - .5, (v - .5) * 1.4); return Math.max(0, 1 - Math.abs(d - .42) * 4); };
// Mountains: sum of ridges
const ridge = (u, v) => { const m = .55 + .18 * Math.sin(u * 6.1) * Math.cos(u * 2.3) + .06 * Math.sin(u * 23);
  return v > m ? Math.min(1, (v - m) * 3) : 0; };
```
To use an image as the source, draw it to an offscreen canvas, read the luminance per cell, and map it to `chars`. Color per cell lets you make green trees and blue mountains (the color version from post 24).

### 3.2 Pixel dither dissolve (designs.here, Drizzle)
A solid sky color that breaks into squares which thin out toward white.
```js
function ditherBand(canvas, { color = "#1F4FE0", cell = 6, edge = (u) => .55 + .12 * Math.sin(u * 5) }) {
  const w = canvas.width = canvas.clientWidth, h = canvas.height = canvas.clientHeight, ctx = canvas.getContext("2d");
  const bayer = [[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]];
  ctx.fillStyle = color;
  for (let y = 0; y < h; y += cell) for (let x = 0; x < w; x += cell) {
    const u = x / w, v = y / h, t = (edge(u) - v) / 0.25 + 0.5;          // 1 above the edge, 0 below
    const thr = (bayer[(y / cell) & 3][(x / cell) & 3] + .5) / 16;
    if (t > thr) ctx.fillRect(x, y, cell - 1, cell - 1);
  }
}
```
Add one tiny illustrated SVG object sitting on the edge (a sailboat, an umbrella person). That object is the focal point.

### 3.3 Charge bars (Baked energy)
A row of vertical bars at staggered heights, each with a vertical gradient from the dark bg → emerald → lime → near-white glow. Use CSS only:
```css
.bars{display:grid;grid-template-columns:repeat(15,1fr);align-items:end;height:42vh}
.bars i{height:var(--h);background:linear-gradient(to top,#05140F 0%,#1FA463 28%,#C6F33A 52%,#F4FFE0 66%,#1FA463 82%,#05140F 100%)}
```
Animate `--h` slowly only if it represents something (live charge). Translate the idea to any product: a metaphor drawn from the product's data.

### 3.4 Light sources (Ember Signal, Night Blue)
A single light that belongs to a scene. It is **not** a decorative orb.
```css
/* Eclipse / void */
.eclipse{background:radial-gradient(closest-side at 50% 52%, #000 0 58%, #3A0600 66%, #980901 72%, #F15606 82%, #FF8A3D 92%, #F15606 100%)}
/* Horizon arc (Lucen) */
.horizon{background:radial-gradient(120% 60% at 50% 110%, #FFFFFF 0%, #B9C6E6 18%, #4C7FD9 34%, #0A0F2C 62%)}
/* Dawn sky (Zuno) */
.dawn{background:linear-gradient(#020A2E 0%, #0B3FD9 38%, #0A84FF 56%, #36C2FF 68%, #BFE9FF 84%, #FFFFFF 100%)}
/* Bottom ember (dark onboarding) */
.ember-floor{background:radial-gradient(90% 45% at 50% 105%, #F15606 0%, #8A1B04 38%, #0B0B0B 70%)}
```
Always add `.grain` on top. Never hue-shift into purple.

### 3.5 Oil streak / brush texture (True Metrics, Outly)
```html
<svg class="oil" viewBox="0 0 800 600" preserveAspectRatio="none" aria-hidden="true">
  <filter id="streak"><feTurbulence type="fractalNoise" baseFrequency="0.004 0.06" numOctaves="4" seed="7"/>
    <feColorMatrix type="matrix" values="0 0 0 0 .62  0 0 0 0 .73  0 0 0 0 .54  0 0 0 -1.6 1.2"/></filter>
  <rect width="100%" height="100%" fill="#F6F4EE"/><rect width="100%" height="100%" filter="url(#streak)"/>
</svg>
```
Stack 2–3 layers with different seeds and color matrices (sage, butter, sky) and blend with `mix-blend-mode: multiply`. A low x-frequency and a high y-frequency give horizontal streaks.

### 3.6 Window-light shadows (Tactile Desk)
```css
.daylight::before{content:"";position:absolute;inset:-20%;pointer-events:none;transform:rotate(-18deg);
  background:repeating-linear-gradient(90deg,transparent 0 120px,rgba(40,30,20,.05) 120px 150px,transparent 150px 190px,rgba(40,30,20,.035) 190px 260px);
  filter:blur(18px)}
```

### 3.7 Structure textures (use only where they mean something)
```css
.lined{background-image:repeating-linear-gradient(#0000 0 27px, rgba(0,0,0,.035) 27px 28px)}
.dotgrid{background-image:radial-gradient(rgba(0,0,0,.07) 1px, transparent 1.2px);background-size:22px 22px}
.hatch{background:repeating-linear-gradient(135deg, var(--line) 0 1px, transparent 1px 7px)}
.gutters{background:linear-gradient(var(--line),var(--line)) left/1px 100% no-repeat,
                    linear-gradient(var(--line),var(--line)) right/1px 100% no-repeat}
```
Crosshair marks at gutter intersections: small absolutely positioned `+` glyphs (mono 12px, `--ink-3`) at each section boundary.

### 3.8 Isometric line art
Only if you can draw it well. Use SVG with `transform: matrix(0.866,0.5,-0.866,0.5,0,0)` for isometric planes, 1px strokes in `--ink`, white fills, and one accent-lit element. Otherwise, use a real product UI instead.

## 4. Mascots and characters (Playful World)

Hand-coding mascots in SVG usually looks crude. Do one of these:
- ask the user for character art;
- build a **geometric** mascot system from simple shapes (circle, rounded-square squircle, blob from `squirclePath`), with 2 dot eyes and a mouth line, in the brand's hues (no purple or pink), and give each one a pose via rotation and a prop icon;
- use an image slot with a note.

Keep one consistent system across all sections.
