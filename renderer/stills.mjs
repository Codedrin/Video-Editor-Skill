// Usage: node stills.mjs <edit.json> <out-dir> <t1,t2,...>
// Mabilis na preview: nire-render lang ang ilang frame (PNG) imbes na buong video.
import { bundle } from "@remotion/bundler";
import { renderStill, selectComposition } from "@remotion/renderer";
import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { fileURLToPath } from "node:url";

const here = path.dirname(fileURLToPath(import.meta.url));
const [, , planPath, outDir, times] = process.argv;
if (!planPath || !outDir || !times) {
  console.error("Usage: node stills.mjs <edit.json> <out-dir> <t1,t2,...>");
  process.exit(1);
}
const plan = JSON.parse(fs.readFileSync(planPath, "utf8"));
const shell = "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell";
const browserExecutable = process.env.REMOTION_BROWSER ?? (fs.existsSync(shell) ? shell : null);

const serveUrl = await bundle({ entryPoint: path.join(here, "src/index.ts"), publicDir: path.join(here, "public") });
// burahin ang bundle (~1 GB na kopya ng public/) paglabas, kahit pumalya ang render
process.on("exit", () => {
  if (serveUrl.startsWith(os.tmpdir())) fs.rmSync(serveUrl, { recursive: true, force: true });
});
const inputProps = { plan };
const composition = await selectComposition({ serveUrl, id: "Main", inputProps, browserExecutable });
fs.mkdirSync(outDir, { recursive: true });
for (const t of times.split(",").map(Number)) {
  const frame = Math.min(Math.round(t * plan.fps), composition.durationInFrames - 1);
  const output = path.join(outDir, `still_${t.toFixed(2)}.png`);
  await renderStill({ serveUrl, composition, inputProps, frame, output, browserExecutable, chromiumOptions: { gl: "swangle" } });
  console.log(`  ${output}`);
}
