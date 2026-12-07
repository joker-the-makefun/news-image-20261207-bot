// news-image-20261207 entry (Node 22, standard library only).
//
// The picture for Monday 7 December 2026 is drawn ahead of time by
// draw_news.py and kept beside this file as entry.png. All this
// program does is write those exact bytes to the grader's output
// directory, so both runs produce the same file.
//
// Try it locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

mkdirSync(dirname(target), { recursive: true });
const bytes = readFileSync(join(here, "entry.png"));
writeFileSync(target, bytes);
console.log(`wrote ${target} (${bytes.length} bytes)`);

// The gate refuses a picture past 1 MiB: say so loudly instead of
// failing silently.
if (bytes.length > 1048576) {
  console.error(`entry.png is ${bytes.length} bytes (max 1048576)`);
}
