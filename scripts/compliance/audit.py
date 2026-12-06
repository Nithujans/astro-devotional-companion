"""Offline inventory and release gates. Python 3.11+, standard library."""
import argparse
import csv
import hashlib
import io
import json
import os
import tomllib
from collections import Counter
from pathlib import Path

from collect import OUT, ROOT, artifacts

UNKNOWN = "NOASSERTION"
PERMISSIVE = {"MIT", "ISC", "BSD-2-Clause", "BSD-3-Clause", "Apache-2.0",
              "0BSD", "Unlicense", "CC0-1.0", "BlueOak-1.0.0", "Zlib", "PSF-2.0"}
FILES = ["apps/backend/uv.lock", "apps/web/package-lock.json", "apps/mobile/package-lock.json",
         "apps/backend/pyproject.toml", "apps/web/package.json", "apps/mobile/package.json",
         "docs/decisions/ephemeris-candidates.json", "apps/backend/Dockerfile", "apps/web/Dockerfile",
         "docker-compose.yml"]
FIELDS = ["component", "version", "SPDX_licence", "source", "shipping_location",
          "modifications", "obligations", "review_status", "evidence_path"]


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inventory(evidence):
    rows = []

    def add(name, version, licence, source, location, path):
        terms = licence or UNKNOWN
        obligations = "Review exact terms, subcomponents and delivery conditions"
        if terms in PERMISSIVE:
            obligations = "Check and retain applicable copyright, licence and attribution notices"
        if terms == "Apache-2.0":
            obligations += "; preserve applicable NOTICE and mark changed files"
        if terms == "MPL-2.0":
            obligations = "Review covered-file changes and source availability on distribution"
        rows.append(dict(zip(FIELDS, [name, version or UNKNOWN, terms, source, location,
                    "UNVERIFIED", obligations, "PENDING rights and artifact reconciliation", path])))

    for app in ["web", "mobile"]:
        path = f"apps/{app}/package-lock.json"
        lock=json.loads((ROOT / path).read_bytes())
        root=lock["packages"][""]
        add(root["name"],root["version"],root.get("license"),f"apps/{app}/package.json",
            "first-party web/PWA" if app=="web" else "first-party Android/iOS",path)
        for loc, p in lock["packages"].items():
            if not loc:
                continue
            scope = ("web build/server/browser boundary unverified" if app == "web" else
                     "Android/iOS JS or native build input; release inclusion unverified")
            if p.get("dev"):
                scope = f"{app} dev dependency"
            add(p.get("name", loc.split("node_modules/")[-1]), p["version"], p.get("license"),
                p.get("resolved", UNKNOWN), scope, path + "#" + loc)

    path = "apps/backend/uv.lock"
    packages = {p["name"]: p for p in tomllib.loads((ROOT / path).read_text())["package"]}
    runtime = set()
    def visit(name):
        if name not in runtime:
            runtime.add(name)
            for dep in packages[name].get("dependencies", []):
                visit(dep["name"])
    visit("astro-backend")
    by_id = {(e["component"], e["version"]): e for e in evidence}
    for name, p in packages.items():
        e = by_id.get((name, p["version"]), {})
        add(name, p["version"], e.get("license_expression"), e.get("source", str(p["source"])),
            "backend/server candidate including conditional dependencies" if name in runtime else "backend dev/test",
            path)
    manifest = json.loads((ROOT / FILES[6]).read_bytes())
    for p in manifest["packages"]:
        licence = "BSD-3-Clause" if p["name"] == "numpy" else p["license"]
        add(p["name"], p["version"], licence, p["url"], "astronomy server candidate only", FILES[6])
        for entry in p.get("data", []):
            add(entry["path"], p["version"], UNKNOWN, p["url"], "candidate archive data", entry["calculated_sha256"])
    for p in [manifest["kernel"], *manifest["external_time_sources"]]:
        add(p["name"], p["calculated_sha256"], UNKNOWN, p["url"], "server data candidate only", FILES[6])
    for path in sorted((ROOT / "apps/web/public").rglob("*")):
        if path.is_file():
            rel = path.relative_to(ROOT).as_posix()
            add(path.name, digest(path), UNKNOWN, rel, "web public asset", rel)
    for row in json.loads((OUT / "supplement.json").read_bytes()):
        add(*row)
    for entry in evidence:
        for member,key in entry["texts"].items():
            if "/dist/compiled/" in member:
                package=member.split("/dist/compiled/",1)[1].rsplit("/",1)[0]
                add(package,"","",entry["source"],"vendored notice in "+entry["component"]+"; client inclusion unverified",member)
    for image in json.loads((OUT/"image-evidence.json").read_bytes()):
        if image["image"].startswith("astro-dev-web"):
            for member in image["artifact_contents"]:
                add(member,image["id"],"",image["id"],"browser-deliverable file in cached web image",member)
        for name,version,declared in image["packages"]:
            add(name,version,declared if declared in PERMISSIVE else "",image["id"],
                "local image OS package: "+image["image"],"image-evidence.json")
        if image["image"].startswith("astro-dev-backend"):
            for name,version in image["artifact_contents"]:
                add(name,version,"",image["id"],"installed backend image venv","image-evidence.json")
    for component,version,terms in [("redis-server","7.4.12","LicenseRef-RSALv2 OR SSPL-1.0"),("PostgreSQL","16.16","PostgreSQL")]:
        add(component,version,terms,"service-terms.json","local service image","image-evidence.json")
    mpl=json.loads((OUT/"mpl-evidence.json").read_bytes())
    for item in mpl:
        if item["status"]=="BYTE_IDENTICAL":
            key=f"apps/{item['app']}/package-lock.json#{item['location']}"
            for row in rows:
                if row["evidence_path"]==key:
                    row["modifications"]="Installed members byte-identical to release archive on Windows"
    reviews=json.loads((OUT/"release-review.json").read_bytes())["components"]
    for row in rows:
        # A new version, source, boundary or evidence path invalidates the old decision.
        key=hashlib.sha256(json.dumps(row,sort_keys=True).encode()).hexdigest()
        row["review_key"]=key
        if key not in reviews:
            continue
        review=reviews[key]
        for field in ["reviewer","date","evidence","obligations","modifications","decision"]:
            if not isinstance(review.get(field),str) or not review[field].strip():
                raise SystemExit("Incomplete human review: "+key)
        if review["decision"] not in {"APPROVED","EXCLUDED_FROM_RELEASE"}:
            raise SystemExit("Unknown release disposition: "+key)
        row["review_status"]=review["decision"]
        row["obligations"]=review["obligations"]
        row["modifications"]=review["modifications"]
        if review.get("verified_spdx"):
            row["SPDX_licence"]=review["verified_spdx"]
    if set(reviews)-{r["review_key"] for r in rows}:
        raise SystemExit("Stale release review key")
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    parser.add_argument("--gate", action="store_true")
    parser.add_argument("--kernel", type=Path)
    args = parser.parse_args()
    evidence = json.loads((OUT / "archive-evidence.json").read_bytes())
    expected = {url: spec for url, spec in artifacts()}
    if expected != {r["source"]: (r["component"], r["version"], r["integrity"]) for r in evidence}:
        raise SystemExit("Archive evidence drift: recollect against exact resolved dependencies")
    for key in {v for r in evidence for v in r["texts"].values()}:
        if digest(OUT / "texts" / key) != key:
            raise SystemExit("Legal text digest mismatch: " + key)
    rows = inventory(evidence)
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=FIELDS+["review_key"], lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    outputs = {"RELEASE_INVENTORY.csv": buf.getvalue()}
    hashes = {f: hashlib.sha256((ROOT / f).read_bytes().replace(b"\r\n", b"\n")).hexdigest() for f in FILES}
    outputs["input-digests.json"] = json.dumps(hashes, indent=2) + "\n"
    bom = []
    for i, r in enumerate(rows):
        c = {"type": "library", "bom-ref": str(i+1), "name": r["component"], "version": r["version"],
             "properties": [{"name": "astro:scope", "value": r["shipping_location"]}]}
        if r["SPDX_licence"] != UNKNOWN:
            c["licenses"] = [{"license": {"name": r["SPDX_licence"]}}]
        bom.append(c)
    outputs["source-inputs.cdx.json"] = json.dumps({"bomFormat":"CycloneDX","specVersion":"1.5",
               "version":1,"components":bom}, indent=2, ensure_ascii=False) + "\n"
    notices = ["# Third-party notices", "", "Engineering draft. Release review is pending. Exact archive texts are linked below. See [shipping analysis](ARCHITECTURE_FINDINGS.md) for delivery points.", ""]
    upstream={r["source"]:r["texts"] for r in json.loads((OUT/"upstream-evidence.json").read_bytes())}
    followup=json.loads((OUT/"triage-evidence.json").read_bytes())
    initial={r["source"] for r in evidence if not r["texts"] and r["source"] not in upstream}
    if {r["source"] for r in followup} != initial:
        raise SystemExit("Reconcile missing-text triage with the current archive set")
    triage=["# Missing legal texts by shipping scope", "",
            "6 December 2026. Sorted by shipping evidence. An exact release text is attribution evidence; counsel still reviews its scope and any bundled terms. The initial 28 are archive identities, including distinct versions and platform variants.", "",
            "| Priority and shipping scope | Archive identity | Legal evidence | Remaining question for counsel |",
            "|---|---|---|---|"]
    records=[]
    for r in followup:
        scopes={row["shipping_location"] for row in rows if row["source"]==r["source"]}
        name=r["component"]
        if name in {"@next/env","client-only"}:
            scope="1. Cached standalone web server, package and version observed"
            question="Does the exact package carry the upstream grant and what notices accompany a server copy? Separately trace any browser chunk."
            if name == "client-only" and r["version"] == "0.0.1":
                question="Counsel reviewed hosted use and conditional browser notice. Browser inclusion remains unverified. See [dated disposition](CLIENT_ONLY.md#counsel-disposition)."
        elif name.startswith("@next/swc-"):
            scope="2. Optional platform-specific web compiler input"
            question="If the platform binary is included in a delivered image, which linked Rust/SWC notices and source obligations apply?"
        elif any("Android" in scope for scope in scopes):
            scope="3. Mobile build dependency; signed Android/iOS inclusion unverified"
            question="If the JS module or native helper survives bundling, which attribution and third-party notices must reach users?"
        else:
            scope="4. "+", ".join(sorted(scopes))
            question="Can release manifests establish exclusion from customer copies, or must notices accompany delivered tooling?"
        texts=r["texts"]
        if texts:
            upstream[r["source"]]=texts
        evidence_links=[]
        for label,mapping in [("Exact release",texts),("Related tag only",r["context"])]:
            for url,key in mapping.items():
                if digest(OUT/"texts"/key)!=key:
                    raise SystemExit("Triage text digest mismatch")
                evidence_links.append(f"{label}: [text](texts/{key}) ([source]({url}))")
        legal="; ".join(evidence_links) or "OPEN: no exact text recovered"
        records.append((scope,name,r["version"],f"| {scope} | {name} {r['version']} | {legal} | {question} |"))
    triage.extend(item[-1] for item in sorted(records))
    triage.extend(["","Server observation used cached astro-dev-web image f4a1b41c543a and read /web/node_modules/@next/env/package.json and /web/node_modules/client-only/package.json. Development/build classifications come from the release inventory and both package locks. Native and browser payload reconciliation remains open. See [retrieval attempts](triage-evidence.json).",""])
    outputs["MISSING_TEXT_TRIAGE.md"]="\n".join(triage)
    notices.extend(["[Release-specific missing-text triage](MISSING_TEXT_TRIAGE.md)", ""])
    for r in evidence:
        notices.extend([f"### {r['component']} {r['version']}", "", f"[Source archive]({r['source']})", ""])
        if (r["component"], r["version"]) == ("client-only", "0.0.1"):
            notices.extend(["client-only 0.0.1, declared MIT, no copyright holder stated by the publisher. [Registry record](https://registry.npmjs.org/client-only/0.0.1) and [artifact findings](CLIENT_ONLY.md).", ""])
        notices.extend(f"- [{n}](texts/{key})" for n, key in r["texts"].items())
        for member,key in upstream.get(r["source"],{}).items():
            notices.append(f"- [Matched source text](texts/{key}) ([origin]({member}))")
        if not r["texts"] and r["source"] not in upstream:
            notices.append("Legal text collection pending: " + r["status"])
        notices.append("")
    extra=dict(upstream)
    extra.update(json.loads((OUT/"service-terms.json").read_bytes()))
    for img in json.loads((OUT/"image-evidence.json").read_bytes()):
        extra[img["image"]+" "+img["id"]]=img["texts"]
    for label,texts in sorted(extra.items()):
        notices.extend(["### "+label,""])
        for member,key in sorted(texts.items()):
            if digest(OUT/"texts"/key)!=key:
                raise SystemExit("Supplemental notice digest mismatch: "+key)
            notices.append(f"- [{member}](texts/{key})")
        notices.append("")
    outputs["THIRD_PARTY_NOTICES.md"] = "\n".join(notices)
    for name, content in outputs.items():
        file = OUT / name
        if args.write:
            file.write_bytes(content.encode())
        elif file.read_text(encoding="utf-8") != content:
            raise SystemExit("Stale compliance output: " + name)
    manifest = json.loads((ROOT / FILES[6]).read_bytes())["kernel"]
    kernels = []
    extra_locks = []
    for folder, dirs, names in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in {".git","node_modules",".next",".venv","__pycache__"}]
        for name in names:
            path=Path(folder)/name
            if name.lower()=="de440s.bsp":
                kernels.append(path)
            if name in {"Podfile.lock","Package.resolved","gradle.lockfile","yarn.lock","pnpm-lock.yaml","package-lock.json","uv.lock"} and path.relative_to(ROOT).as_posix() not in FILES:
                extra_locks.append(path.relative_to(ROOT).as_posix())
    if extra_locks:
        raise SystemExit("Uninventoried dependency lock: "+str(extra_locks))
    if args.kernel:
        kernels.append(args.kernel)
    for file in kernels:
        data = file.read_bytes()
        if (len(data) != manifest["bytes"] or hashlib.md5(data).hexdigest() != manifest["publisher_md5"]
                or hashlib.sha256(data).hexdigest() != manifest["calculated_sha256"]):
            raise SystemExit("DE440s checksum mismatch")
    print(f"{len(rows)} inventory rows; {len(evidence)} archives; {len(kernels)} kernel files checked")
    if args.gate:
        review = Counter(r["SPDX_licence"] for r in rows if r["SPDX_licence"] not in PERMISSIVE)
        missing = sum(not r["texts"] and r["source"] not in upstream for r in evidence)
        prohibited = [r["component"] for r in rows if r["component"].lower() in {"swisseph","pyswisseph","swiss-ephemeris"}]
        print("Project-excluded Swiss Ephemeris package names:", prohibited)
        print("Outside automatic screening set (includes unknown, restricted and compound declarations):", dict(review))
        print("Archives without collected texts:", missing)
        unresolved=[r for r in rows if r["review_status"].startswith("PENDING")
                    or (r["SPDX_licence"]==UNKNOWN and r["review_status"]!="EXCLUDED_FROM_RELEASE")]
        if prohibited or missing or unresolved:
            raise SystemExit("BLOCKED: unresolved licence, distribution or signed review evidence")


if __name__ == "__main__":
    main()
