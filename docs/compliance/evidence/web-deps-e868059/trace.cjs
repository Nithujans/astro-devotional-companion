// Run with Node 24 inside the unmodified web build and runtime images.
const fs = require("node:fs");
const path = require("node:path");
const crypto = require("node:crypto");
const hash = data => crypto.createHash("sha256").update(data).digest("hex");
const names = ["@humanfs/types", "esrecurse", "natural-compare"];
const read = p => fs.readFileSync(p);
const json = p => JSON.parse(read(p));
function files(root) {
  return fs.readdirSync(root, { withFileTypes: true }).flatMap(e => {
    const p = path.join(root, e.name);
    return e.isDirectory() ? files(p) : [p];
  }).sort();
}
function evidence(p) {
  return fs.lstatSync(p).isSymbolicLink() ? { link: fs.readlinkSync(p) } : { sha256: hash(read(p)) };
}
function dependencies() {
  const lock = json("package-lock.json").packages;
  return names.map(name => {
    const root = "node_modules/" + name;
    const pkg = json(root + "/package.json");
    const members = files(root);
    const code = members.filter(p => /\.(?:[cm]?js|ts)$/.test(p));
    const record = { name, version: pkg.version, integrity: lock[root].integrity,
      dev: lock[root].dev, parents: Object.keys(lock).filter(p => lock[p].dependencies?.[name]),
      members, code: Object.fromEntries(code.map(p => [p, hash(read(p))])) };
    if (name === "@humanfs/types") {
      record.exports = pkg.exports;
      record.transpiled = require("typescript").transpileModule(read(root + "/" + pkg.types).toString(),
        { compilerOptions: { module: require("typescript").ModuleKind.ESNext } }).outputText.trim();
    }
    return record;
  });
}
if (process.argv[2] === "build") {
  const traces = files(".next").filter(p => p.endsWith(".nft.json") && !p.startsWith(".next/standalone/"));
  console.log(JSON.stringify({ lockSHA256: hash(read("package-lock.json")), packages: dependencies(),
    nft: traces.map(p => ({ path:p, ...evidence(p), matches:json(p).files.filter(f => names.some(n => ("/"+f+"/").includes("/node_modules/"+n+"/"))) })) }, null, 2));
} else {
  const refs = json("/tmp/build-evidence.json").packages;
  const all = files(".").filter(p => !p.startsWith(".next/cache/"));
  const tree = all.map(p => [p,evidence(p)]);
  const browser = p => p.startsWith(".next/static/") || p.startsWith("public/");
  const scans = {};
  for (const [scope,paths] of Object.entries({ server:all.filter(p=>!browser(p)), browser:all.filter(browser) })) {
    const matches = Object.fromEntries(names.map(n=>[n,{paths:[],identicalCode:[],literal:[]}]));
    for (const p of paths) {
      const regular = !fs.lstatSync(p).isSymbolicLink();
      const data = regular ? read(p) : null;
      const digest = data && hash(data);
      for (const ref of refs) {
        const result = matches[ref.name];
        if (("/"+p+"/").includes("/node_modules/"+ref.name+"/")) result.paths.push(p);
        if (Object.values(ref.code).includes(digest)) result.identicalCode.push(p);
        if (data && data.includes(Buffer.from(ref.name))) result.literal.push(p);
      }
    }
    scans[scope] = { fileCount:paths.length, matches, maps:paths.filter(p=>p.endsWith(".map")),
      treeSHA256:hash(JSON.stringify(tree.filter(([p])=>paths.includes(p)))) };
  }
  console.log(JSON.stringify({buildId:read(".next/BUILD_ID").toString().trim(), scans,
    browserFiles:Object.fromEntries(tree.filter(([p])=>browser(p))),
    serverBundles:Object.fromEntries(tree.filter(([p])=>p==="server.js" || (p.startsWith(".next/server/") && p.endsWith(".js"))))},null,2));
}
