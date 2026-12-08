// Keep the dev server's generated files and lock separate from the developer's app.
import { cpSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const destination = ".next/recovery-app";
mkdirSync(destination, { recursive: true });
for (const entry of [
  "src",
  "public",
  "package.json",
  "next.config.mjs",
  "tsconfig.json",
]) {
  cpSync(entry, join(destination, entry), { recursive: true });
}
