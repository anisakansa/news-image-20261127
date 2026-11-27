import { copyFileSync, mkdirSync } from "node:fs";

// Copy the pre-drawn front page to the output path.
// Deterministic: same input bytes, same output bytes, every run.
// The image is THE WORLD TODAY, a newspaper front page summing up
// Friday 27 November 2026: 3 lead stories plus 20 more from that day.
mkdirSync("output", { recursive: true });
copyFileSync("entry.png", "output/entry.png");
