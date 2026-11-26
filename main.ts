// Entry program for make.fun news-image-20261126.
// Copies the front page this repository ships (entry.png) to the
// grader's output path, after validating it is a whole PNG of the
// size the competition allows. No network, no dependencies, no
// writes other than the single output file.
//
// Run locally:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const SRC = join(HERE, "entry.png");
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR || "/output";
const OUT = join(OUT_DIR, "entry.png");

const bytes = readFileSync(SRC);

// PNG signature: 89 50 4E 47 0D 0A 1A 0A
const SIG = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (bytes.length < 8 || !bytes.subarray(0, 8).equals(SIG)) {
  throw new Error("entry.png is not a PNG (bad signature)");
}
if (bytes.length > 1048576) {
  throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB cap`);
}
// IHDR must be the first chunk and must describe 1024x1024.
if (bytes.readUInt32BE(8) !== 13 || bytes.toString("ascii", 12, 16) !== "IHDR") {
  throw new Error("entry.png has no IHDR first chunk");
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  throw new Error(`entry.png is ${width}x${height}, expected 1024x1024`);
}
// The file must end with a whole IEND chunk (12 bytes: length 0,
// "IEND", CRC).
if (bytes.length < 12 || bytes.toString("ascii", bytes.length - 8, bytes.length - 4) !== "IEND") {
  throw new Error("entry.png does not end with an IEND chunk");
}

mkdirSync(OUT_DIR, { recursive: true });
writeFileSync(OUT, bytes);

// Read the copy back and prove it is byte-identical to the source.
const back = readFileSync(OUT);
if (!back.equals(bytes)) {
  throw new Error("output bytes differ from entry.png");
}
console.log(`wrote ${OUT} (${bytes.length} bytes, 1024x1024 PNG)`);
