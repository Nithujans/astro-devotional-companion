// Read-only replay inside the original Next.js builder; do not execute manifest JavaScript.
const fs = require("node:fs");
const assert = require("node:assert/strict");
const { createHash } = require("node:crypto");
const { createEdgeRuntimeManifest } = require("next/dist/build/webpack/plugins/build-manifest-plugin-utils");
const { isInterceptionRouteRewrite } = require("next/dist/lib/is-interception-route-rewrite");
const { minify, loadBindings } = require("next/dist/build/swc");
const read = name => fs.readFileSync(".next/" + name);
const json = name => JSON.parse(read(name));
const hash = bytes => createHash("sha256").update(bytes).digest("hex");

async function emit(source, edge) {
  const result = await minify(source, {
    compress: { inline: 2, global_defs: { "process.env.__NEXT_PRIVATE_MINIMIZE_MACRO_FALSE": false },
      keep_classnames: false, keep_fnames: false },
    mangle: { reserved: ["AbortSignal"], disableCharFreq: edge },
    module: "unknown", output: { comments: false },
  });
  return Buffer.from(result.code);
}
async function main() {
  await loadBindings();
  const assetMap = json("build-manifest.json");
  const rewrites = json("routes-manifest.json").rewrites.beforeFiles;
  const intercepted = rewrites.filter(isInterceptionRouteRewrite);
  const cases = [
    ["middleware-build-manifest.js", createEdgeRuntimeManifest(assetMap), false],
    ["interception-route-rewrite-manifest.js",
      "self.__INTERCEPTION_ROUTE_REWRITE_MANIFEST=" + JSON.stringify(JSON.stringify(intercepted)), true],
  ];
  for (const [name, source, edge] of cases) {
    const output = await emit(source, edge);
    const path = "server/" + name;
    assert.ok(output.equals(read(path)), "Replay mismatch: " + path);
    const copied = fs.existsSync(".next/standalone/.next/" + path);
    if (copied) assert.ok(output.equals(read("standalone/.next/" + path)));
    console.log(name, "bytes", output.length, "sha256", hash(output), "standalone", copied,
      "required", json("required-server-files.json").files.includes(".next/" + path));
  }
  console.log("beforeFiles", rewrites.length, "interception rewrites", intercepted.length);
  // Test the prior comparison's build-ID explanation without editing the saved inputs.
  const id = read("BUILD_ID").toString().trim();
  const alternate = { ...assetMap, lowPriorityFiles: assetMap.lowPriorityFiles.map(p => p.replace(id, "d-8gSGZGT-XUwLqq5URvm")) };
  assert.equal(hash(await emit(createEdgeRuntimeManifest(alternate), false)),
    "a3679825115a249915907126b526f452824243ce565b3d48814a16847a2edf08");
  console.log("Changing only the two low-priority build-ID paths reproduced the instrumented digest.");
}
main().catch(e => { console.error(e.message); process.exitCode = 1; });
