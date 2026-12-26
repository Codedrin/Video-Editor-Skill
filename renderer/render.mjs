// Usage: node render.mjs <edit.json> <output.mp4>
// Nire-render ang lahat ng visuals (captions, emoji, effects) sa ibabaw ng video. Walang audio.
import { bundle } from "@remotion/bundler";
import { renderMedia, selectComposition } from "@remotion/renderer";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const [, , planPath, outPath] = process.argv;
if (!planPath || !outPath) {
  console.error("Usage: node render.mjs <edit.json> <output.mp4>");
  process.exit(1);
}

const plan = JSON.parse(fs.readFileSync(planPath, "utf8"));
const browserExecutable =
  process.env.REMOTION_BROWSER ??
  (fs.existsSync("/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell")
    ? "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell"
    : null);

console.log("  bundling...");
const serveUrl = await bundle({
  entryPoint: path.join(here, "src/index.ts"),
  publicDir: path.join(here, "public"),
});
// burahin ang bundle (~1 GB na kopya ng public/) paglabas, kahit pumalya ang render
process.on("exit", () => {
  if (serveUrl.startsWith(os.tmpdir())) fs.rmSync(serveUrl, { recursive: true, force: true });
});

const inputProps = { plan };
const composition = await selectComposition({ serveUrl, id: "Main", inputProps, browserExecutable });

let last = -1;
await renderMedia({
  serveUrl,
  composition,
  inputProps,
  codec: "h264",
  crf: 20,
  muted: true,
  outputLocation: outPath,
  browserExecutable,
  concurrency: Math.max(1, Math.min(os.cpus().length, 8)),
  chromiumOptions: { gl: "swangle" },
  onProgress: ({ progress }) => {
    const p = Math.floor(progress * 10);
    if (p !== last) {
      last = p;
      process.stdout.write(`  render ${p * 10}%\n`);
    }
  },
});
console.log(`  saved ${outPath}`);
