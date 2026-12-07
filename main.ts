// Entry program for the news-image-20261207 bounty (Node 22, standard
// library only). The picture for Monday 7 December 2026 lives next to
// this file as entry.png (drawn ahead of time by draw_news.py); this
// program writes those exact bytes to the grader's output directory.
// Run locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const destination = join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output',
                         'entry.png');

mkdirSync(dirname(destination), { recursive: true });
const bytes = readFileSync(join(here, 'entry.png'));
writeFileSync(destination, bytes);
console.log(`wrote ${destination} (${bytes.length} bytes)`);

// Local feedback only: the gate refuses a picture past 1 MiB, so say so
// on stderr instead of failing silently.
if (bytes.length > 1048576) {
  console.error(`entry.png is ${bytes.length} bytes (max 1048576)`);
}
