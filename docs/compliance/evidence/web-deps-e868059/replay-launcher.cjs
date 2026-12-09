// Run with Node from /web in the candidate build image; only the disposable scratch tree is written.
const fs = require("node:fs/promises");
const path = require("node:path");
const os = require("node:os");
const { createHash } = require("node:crypto");
const assert = require("node:assert/strict");
const { copyTracedFiles } = require("next/dist/build/utils");
const sha = data => createHash("sha256").update(data).digest("hex");

async function main() {
  const scratch = await fs.mkdtemp(path.join(os.tmpdir(), "next-launcher-"));
  const manifest = JSON.parse(await fs.readFile(".next/required-server-files.json", "utf8"));
  const dir = manifest.appDir;
  const distDir = path.join(scratch, manifest.config.distDir);
  const original = await fs.readFile(".next/standalone/server.js");
  assert.equal(sha(original), "61a730c001c6bb20ef1ebf682ae2d5a5a6267b37eaeffabe8761204218c6a03a");
  await fs.mkdir(distDir);
  await fs.copyFile(path.join(dir, "package.json"), path.join(scratch, "package.json"));
  // File-trace membership controls copying beside the launcher. Test launcher generation only.
  await fs.writeFile(path.join(distDir, "next-server.js.nft.json"), '{"version":1,"files":[]}');
  await copyTracedFiles(scratch, distDir, [], [], scratch, manifest.config,
    { middleware: {}, functions: {} }, false, false, new Set());
  const generated = await fs.readFile(path.join(distDir, "standalone/server.js"));
  assert.ok(generated.equals(original), "replay differs from original launcher");
  const config = JSON.stringify({ ...manifest.config, distDir: "./" + path.relative(scratch, distDir) });
  const marker = Buffer.from("const nextConfig = ");
  const offset = original.indexOf(marker) + marker.length;
  assert.ok(offset >= marker.length);
  const end = offset + Buffer.byteLength(config);
  assert.equal(original.subarray(offset,end).toString(), config);
  const regions = { prefix: original.subarray(0,offset), config: original.subarray(offset,end),
    suffix: original.subarray(end) };
  console.log(JSON.stringify({ sha256: sha(generated), bytes: generated.length,
    moduleType: JSON.parse(await fs.readFile("package.json")).type,
    distDir: manifest.config.distDir, regions: Object.fromEntries(Object.entries(regions)
      .map(([name, bytes]) => [name, { bytes: bytes.length, sha256: sha(bytes) }])) }, null, 2));
}
main().catch(error => { console.error(error.message); process.exitCode = 1; });
