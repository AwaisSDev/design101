#!/usr/bin/env node
/* shoot.js: screenshot a build for the Design 101 audit.
 *
 *   node shoot.js <index.html | http://url> [outDir] [--states=empty,loading,error,signature]
 *
 * For each viewport (desktop 1440x900, mobile 390x844) it saves:
 *   <out>/desktop-fold.png  <out>/desktop-full.png  <out>/mobile-fold.png  <out>/mobile-full.png
 * For each --states entry it loads the page with ?state=<name> and saves
 *   <out>/state-<name>-desktop.png and <out>/state-<name>-mobile.png (first viewport, scrolled to
 *   [data-state-anchor] if the page marks one).
 *
 * State convention for builds: the page reads `new URLSearchParams(location.search).get('state')`
 * and renders that state (loading / empty / error / pending / signature…) on load. Put
 * data-state-anchor on the element the state is about. Put it on the TOP of the relevant region (a heading
 * or the panel itself, not a tall wrapper); the shot scrolls it to 24px below the viewport top. This lets the audit SEE states and the
 * signature moment, not just the default page.
 *
 * Waits for network idle, document.fonts.ready and two animation frames, plus 700ms for canvas art.
 * Motion is not reduced, so you see what users see. Shoot again with --reduced to check the
 * reduced-motion version.
 */
const path = require("path");
const fs = require("fs");
const { chromium } = require("playwright");

const args = process.argv.slice(2);
const target = args.find((a) => !a.startsWith("--"));
if (!target) { console.error("usage: node shoot.js <index.html|url> [outDir] [--states=a,b] [--reduced]"); process.exit(2); }
const outDir = args.filter((a) => !a.startsWith("--"))[1] || path.join(path.dirname(path.resolve(target)), "shots");
const states = (args.find((a) => a.startsWith("--states=")) || "").replace("--states=", "").split(",").filter(Boolean);
const reduced = args.includes("--reduced");
const base = /^https?:/.test(target) ? target : "file://" + path.resolve(target);
fs.mkdirSync(outDir, { recursive: true });

const VIEWPORTS = [["desktop", 1440, 900], ["mobile", 390, 844]];

async function settle(page) {
  await page.waitForLoadState("networkidle").catch(() => {});
  await page.evaluate(async () => {
    if (document.fonts && document.fonts.ready) await document.fonts.ready;
    await new Promise((r) => requestAnimationFrame(() => requestAnimationFrame(r)));
  });
  await page.waitForTimeout(700);
}

(async () => {
  const browser = await chromium.launch();
  const saved = [];
  for (const [name, w, h] of VIEWPORTS) {
    const ctx = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1, reducedMotion: reduced ? "reduce" : "no-preference" });
    const page = await ctx.newPage();
    const errors = [];
    page.on("pageerror", (e) => errors.push(e.message));
    page.on("console", (m) => { if (m.type() === "error") errors.push(m.text()); });
    await page.goto(base); await settle(page);
    const fold = path.join(outDir, `${name}-fold.png`), full = path.join(outDir, `${name}-full.png`);
    await page.screenshot({ path: fold });
    await page.screenshot({ path: full, fullPage: true });
    saved.push(fold, full);
    const overflow = await page.evaluate(() => document.documentElement.scrollWidth - window.innerWidth);
    if (overflow > 0) console.log(`WARN ${name}: page is ${overflow}px wider than the viewport (horizontal overflow)`);
    for (const st of states) {
      const sep = base.includes("?") ? "&" : "?";
      await page.goto(base + sep + "state=" + encodeURIComponent(st)); await settle(page);
      await page.evaluate(() => {
        document.documentElement.style.scrollBehavior = "auto";
        const a = document.querySelector("[data-state-anchor]");
        if (a) { const y = a.getBoundingClientRect().top + window.scrollY - 24; window.scrollTo({ top: Math.max(0, y), behavior: "instant" }); }
      });
      await page.waitForTimeout(300);
      const p = path.join(outDir, `state-${st}-${name}.png`);
      await page.screenshot({ path: p }); saved.push(p);
    }
    if (errors.length) console.log(`WARN ${name}: console errors:\n  ` + errors.slice(0, 8).join("\n  "));
    await ctx.close();
  }
  await browser.close();
  console.log(saved.join("\n"));
})();
