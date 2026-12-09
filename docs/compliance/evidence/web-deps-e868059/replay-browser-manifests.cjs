// Read-only replay with the installed Next.js builder; emitted JavaScript is never evaluated.
const fs = require("node:fs");
const assert = require("node:assert/strict");
const { createHash } = require("node:crypto");
const { createClientRouterFilter } = require("next/dist/lib/create-client-router-filter");
const { generateClientManifest } = require("next/dist/build/webpack/plugins/build-manifest-plugin");
const { normalizeAppPath } = require("next/dist/shared/lib/router/utils/app-paths");
const { loadBindings, minify } = require("next/dist/build/swc");
const json = name => JSON.parse(fs.readFileSync(".next/" + name));
const digest = bytes => createHash("sha256").update(bytes).digest("hex");

async function main() {
  const comparison = require("/proof/chunk-comparison.json");
  const id = fs.readFileSync(".next/BUILD_ID", "utf8").trim();
  assert.equal(id, comparison.candidateBuildId);
  const rows = comparison.otherJsComparison;
  function expected(buildId, name, side) {
    return rows.find(row => row.path === ".next/static/" + buildId + "/" + name)[side];
  }
  for (const name of ["_buildManifest.js", "_ssgManifest.js"]) {
    const bytes = fs.readFileSync(".next/static/" + id + "/" + name);
    const original = expected(id,name,"original");
    const alternate = expected(comparison.instrumentedBuildId,name,"instrumented");
    assert.equal(digest(bytes),original);
    console.log(name, bytes.length, "candidate", original, "instrumented", alternate);
    if (name === "_ssgManifest.js") assert.equal(original,alternate);
  }
  const map = json("build-manifest.json");
  const rewrites = json("routes-manifest.json").rewrites;
  assert.ok(Object.values(rewrites).every(group => group.length === 0));
  const exp = json("required-server-files.json").config.experimental;
  assert.ok(exp.clientRouterFilter && !exp.clientRouterFilterRedirects);
  const paths = Object.keys(json("server/app-paths-manifest.json")).map(normalizeAppPath);
  const filters = createClientRouterFilter(paths, [], exp.clientRouterFilterAllowedRate);
  assert.ok(Number.isNaN(filters.dynamicFilter.numHashes));
  await loadBindings();
  for (const [side, inputs] of [["original", JSON.parse(JSON.stringify(filters))], ["instrumented", filters]]) {
    const raw = generateClientManifest(map, rewrites, inputs);
    const source = "self.__BUILD_MANIFEST = " + raw + ";self.__BUILD_MANIFEST_CB && self.__BUILD_MANIFEST_CB()";
    const { code } = await minify(source, {
      compress:{inline:2,global_defs:{"process.env.__NEXT_PRIVATE_MINIMIZE_MACRO_FALSE":false},keep_classnames:false,keep_fnames:false},
      mangle:{reserved:["AbortSignal"],disableCharFreq:false},module:"unknown",output:{comments:false},
    });
    const buildId = side === "original" ? id : comparison.instrumentedBuildId;
    console.log(side, "replay", digest(code), "bytes", Buffer.byteLength(code));
    assert.equal(digest(code),expected(buildId,"_buildManifest.js",side));
    if (side === "original") assert.ok(Buffer.from(code).equals(fs.readFileSync(".next/static/"+id+"/_buildManifest.js")));
  }
}
main().catch(e=>{console.error(e.message);process.exitCode=1;});
