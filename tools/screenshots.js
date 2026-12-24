// Creates the pictures for the README from docs/sample-state.json (invented data).
// The clock is fixed, so the pictures only change when the cockpit changes.
// Needs Playwright with Chromium: node tools/screenshots.js
const { chromium } = require("playwright");
const fs = require("fs");
const path = require("path");
const { pathToFileURL } = require("url");

const root = path.join(__dirname, "..");
const page = pathToFileURL(path.join(root, "tracker", "index.html")).href;
const out = path.join(root, "docs", "images");
const sample = fs.readFileSync(path.join(root, "docs", "sample-state.json"), "utf8");
const NOW = new Date("2027-05-03T10:00:00");

const SHOTS = [
  { file: "overview.png", view: "dash", width: 1280, height: 900 },
  { file: "optimise.png", view: "do", width: 1280, height: 900 },
  { file: "phone-overview.png", view: "dash", width: 390, height: 844 },
  { file: "phone-book.png", view: "fly", width: 390, height: 844 },
  { file: "phone-trips.png", view: "trav", width: 390, height: 844 },
];

(async () => {
  fs.mkdirSync(out, { recursive: true });
  const browser = await chromium.launch();
  try {
    await Promise.all(SHOTS.map(async (shot) => {
      const context = await browser.newContext({ viewport: { width: shot.width, height: shot.height }, deviceScaleFactor: 2, locale: "en-GB", timezoneId: "Europe/Berlin" });
      const tab = await context.newPage();
      const errors = [];
      tab.on("pageerror", (e) => errors.push(e.message));
      await tab.clock.setFixedTime(NOW);
      await tab.addInitScript(([state, view]) => {
        localStorage.setItem("mm-tracker-v1", state);
        localStorage.setItem("mm-view", view);
        localStorage.setItem("mm-lang", "en");
      }, [sample, shot.view]);
      await tab.goto(page);
      await tab.waitForSelector(`#view-${shot.view}:not([hidden])`);
      await tab.evaluate(() => document.fonts.ready);
      if (errors.length) throw new Error(`${shot.file}: ${errors.join("; ")}`);
      await tab.screenshot({ path: path.join(out, shot.file) });
      await context.close();
    }));
  } finally {
    await browser.close();
  }
  console.log(`${SHOTS.length} pictures written to docs/images`);
})().catch((e) => { console.error(e); process.exit(1); });
