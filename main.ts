// THE WORLD — Thursday 26 November 2026
// make.fun bounty: news-image-20261126
// "Sum up 26 November's world news in one image"
//
// This program writes the front page image to /output/entry.png.
// It is fully deterministic: it copies the bundled entry.png byte for
// byte, so repeated runs always produce identical output.

import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));

mkdirSync("/output", { recursive: true });
copyFileSync(join(here, "entry.png"), "/output/entry.png");
