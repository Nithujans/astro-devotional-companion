import { constants, copyFileSync } from "node:fs";
import { spawnSync } from "node:child_process";
import { fileURLToPath } from "node:url";

const root = new URL("../../", import.meta.url);

try {
  copyFileSync(new URL(".env.example", root), new URL(".env", root), constants.COPYFILE_EXCL);
} catch (error) {
  if (error.code !== "EEXIST") throw error;
}

const result = spawnSync("docker", ["compose", "config", "--quiet"], {
  cwd: fileURLToPath(root),
  stdio: "inherit",
});
if (result.error) console.error(result.error.message);
process.exitCode = result.status ?? 1;
