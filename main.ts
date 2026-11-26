// Entry program for news-image-20261126.
//
// Copies the repository's entry.png (drawn by render.py) into the output
// directory after basic PNG sanity checks. Deterministic: the same input
// bytes always produce the same output bytes.

import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1024 * 1024;
const MAX_DIM = 1024;

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

const bytes = readFileSync(source);

const PNG_SIGNATURE = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
for (let i = 0; i < PNG_SIGNATURE.length; i++) {
  if (bytes[i] !== PNG_SIGNATURE[i]) {
    throw new Error("entry.png: bad PNG signature");
  }
}
if (bytes.length > MAX_BYTES) {
  throw new Error(`entry.png: ${bytes.length} bytes exceeds ${MAX_BYTES}`);
}
// IHDR width/height sit at fixed offsets 16..24 in a PNG.
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > MAX_DIM || height > MAX_DIM || width === 0 || height === 0) {
  throw new Error(`entry.png: dimensions ${width}x${height} out of range`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);
console.log(`wrote ${target} (${bytes.length} bytes, ${width}x${height})`);
