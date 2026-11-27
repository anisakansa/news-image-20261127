import { copyFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";

// Copy the pre-drawn front page to the grader's output directory.
// Deterministic: same input bytes, same output bytes, every run.
// The image is THE WORLD TODAY, a newspaper front page summing up
// Friday 27 November 2026: 3 lead stories plus 20 more from that day.
//
// The entry image is resolved relative to this file (import.meta.url),
// never relative to the working directory: the grader runs
// `node /bot/main.ts` with the repository read-only at /bot and a
// writable /output, so a cwd-relative "output/" would throw EROFS.
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outputDir, { recursive: true });
copyFileSync(new URL("./entry.png", import.meta.url), join(outputDir, "entry.png"));
