// news-image-20261205 entry (v2) — Node entrypoint.
// The artwork is generated deterministically by tools/make_image.py
// (Pillow). This file just documents how to reproduce entry.png.

import { execFileSync } from "node:child_process";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const script = join(here, "tools", "make_image.py");

execFileSync("python3", [script], { stdio: "inherit" });
console.log("entry.png regenerated");
