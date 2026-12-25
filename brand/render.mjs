// Renders the brand images from brand/*.html into public/.
// Needs puppeteer-core and a Chrome: PUPPETEER_DIR=<dir with node_modules> CHROME=<binary> node brand/render.mjs
import { createRequire } from "module";
import { fileURLToPath } from "url";
import path from "path";
const here = path.dirname(fileURLToPath(import.meta.url));
const pub = path.join(here, "../public");
const require = createRequire(path.join(process.env.PUPPETEER_DIR || here, "x.js"));
const puppeteer = require("puppeteer-core");
const b = await puppeteer.launch({ executablePath: process.env.CHROME, args: ["--no-sandbox", "--allow-file-access-from-files"] });
async function shot(file, w, h, out, radius = "0") {
  const p = await b.newPage();
  await p.setViewport({ width: w, height: h });
  await p.goto("file://" + path.join(here, file), { waitUntil: "networkidle0" });
  await p.evaluate((r) => document.documentElement.style.setProperty("--r", r), radius);
  await p.evaluate(() => document.fonts.ready);
  await p.screenshot({ path: path.join(pub, out), omitBackground: true });
  await p.close();
}
await Promise.all([
  shot("icon.html", 96, 96, "icon-gp-96.png", "22%"),
  shot("icon.html", 180, 180, "icon-gp-180.png"),
  shot("og.html", 1200, 630, "og-gustavo-perin.png"),
]);
await b.close();
