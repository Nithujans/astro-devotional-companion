const assert = require("node:assert/strict");
const fs = require("node:fs");
const { execFileSync } = require("node:child_process");
const path = require("node:path");

function graph(bom) {
  return {
    components: bom.components.map(({ purl, version, hashes, licenses }) =>
      JSON.stringify([purl, version, hashes, licenses])).sort(),
    dependencies: bom.dependencies.map(({ ref, dependsOn }) =>
      JSON.stringify([ref, [...dependsOn].sort()])).sort(),
  };
}

for (const app of ["web", "mobile"]) {
  const stored = JSON.parse(fs.readFileSync("docs/compliance/" + app + ".npm.cdx.json"));
  const args = ["sbom", "--package-lock-only", "--include=dev", "--sbom-format", "cyclonedx", "--offline"];
  const windows = process.platform === "win32";
  const result = execFileSync(windows ? "cmd.exe" : "npm", windows ? ["/d", "/c", "npm.cmd", ...args] : args,
    { cwd: path.join("apps", app), encoding: "utf8", maxBuffer: 16 * 1024 * 1024 });
  assert.deepEqual(graph(JSON.parse(result)), graph(stored), app + " SBOM drift");
  console.log(app, stored.components.length, "package identities and dependency graph verified");
}
