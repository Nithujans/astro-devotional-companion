"""Capture native declarations, development assets and data candidates for offline review."""
import hashlib
import io
import json
import re
import tarfile
import tomllib
from pathlib import Path
from urllib.request import urlopen

from collect import ROOT, OUT, artifacts
import base64

rows = []
def add(name, version, licence, source, location, path):
    rows.append([name, version, licence or "NOASSERTION", source, location, path])

rn = Path("apps/mobile/node_modules/react-native")
catalog = rn / "gradle/libs.versions.toml"
config = tomllib.loads((ROOT / catalog).read_text())
for lib in config["libraries"].values():
    coordinate = lib.get("module") or f"{lib['group']}:{lib['name']}"
    version = lib.get("version", {})
    resolved = config["versions"].get(version.get("ref"), "") if isinstance(version, dict) else version
    add(coordinate, resolved, "", "React Native 0.88.1 Gradle catalog", "Android declared; resolution UNVERIFIED", catalog.as_posix())
for name in ["boost","doubleconversion","fastFloat","fmt","folly","glog","gflags","nlohmannjson"]:
    add(name, config["versions"][name], "", "React Native 0.88.1 Gradle catalog",
        "Android C++ candidate", catalog.as_posix())
for path in sorted((ROOT / rn / "third-party-podspecs").glob("*.podspec")):
    spec = path.read_text()
    v = re.search(r"spec.version\s*=\s*['\"]([^'\"]+)", spec)
    lic = re.search(r":type\s*=>\s*['\"]([^'\"]+)", spec)
    add(path.stem, v[1] if v else "", {"Boost Software License":"BSL-1.0","MIT":"MIT","Apache License, Version 2.0":"Apache-2.0"}.get(lic[1] if lic else ""),
        "React Native 0.88.1 podspec", "iOS pod candidate; resolution UNVERIFIED",path.relative_to(ROOT).as_posix())
hermes = rn / "sdks/hermes-engine/version.properties"
add("Hermes", (ROOT/hermes).read_text().strip().split("=")[-1], "", "React Native 0.88.1",
    "mobile engine candidate; packaged engine UNVERIFIED", hermes.as_posix())
for platform in ["android","ios"]:
    base = ROOT / "apps/mobile/dist" / platform
    assets = json.loads((base/"metadata.json").read_bytes())["fileMetadata"][platform]["assets"]
    for asset in assets:
        p = base / asset["path"].replace("\\","/")
        content = p.read_bytes()
        originals = [s for s in (ROOT/rn/"Libraries/LogBox/UI/LogBoxImages").glob("*.png") if s.read_bytes()==content]
        add(originals[0].name if originals else p.name,hashlib.sha256(content).hexdigest(), "",
            originals[0].relative_to(ROOT).as_posix() if originals else "export metadata",
            platform+" development export; production UNVERIFIED",p.relative_to(ROOT).as_posix())
for name, terms in [("lapack-lite","BSD-3-Clause"),("dragon4","MIT"),("libdivide","Zlib"),
                    ("OpenBLAS","BSD-3-Clause"),("LAPACK","BSD-3-Clause-Open-MPI"),
                    ("libgfortran","GPL-3.0-or-later WITH GCC-exception-3.1"),("libquadmath","LGPL-2.1-or-later"),
                    ("Meson","Apache-2.0"),("spin","BSD-3-Clause"),("tempita","MIT")]:
    add(name,"",terms,"NumPy 2.3.5 Linux wheel licence", "NumPy source/build only" if name in ["Meson","spin","tempita"] else "NumPy server candidate subcomponent",
        "docs/compliance/texts/2046a3130e50b11c01659b3a0d963e6ae0b7436ff8e89cbcfd9e87bc6112d595")
for component,version,evidence in [("uv/python","3.12-bookworm-slim","apps/backend/Dockerfile"),
                                    ("node","24-bookworm-slim","apps/web/Dockerfile"),("postgres","16-alpine","docker-compose.yml"),
                                    ("redis","7-alpine","docker-compose.yml")]:
    add(component,version,"",evidence,"container image input; final OS layers require reconciliation",evidence)
# Inspect libvips' platform-specific bundled library manifest as plain data.
for url,(name,version,integrity) in artifacts():
    if name!="@img/sharp-libvips-linux-x64":
        continue
    data=urlopen(url,timeout=30).read()
    algo,expected=integrity.split("-",1)
    assert hashlib.new(algo,data).digest()==base64.b64decode(expected)
    with tarfile.open(fileobj=io.BytesIO(data)) as archive:
        for m in archive.getmembers():
            if m.name.endswith("versions.json"):
                for library,v in json.load(archive.extractfile(m)).items():
                    add(library,str(v),"",url,"web Linux x64 libvips binary candidate",m.name)
(OUT/"supplement.json").write_text(json.dumps(rows,indent=2)+"\n",encoding="utf-8")
print("Supplemental rows:",len(rows))
