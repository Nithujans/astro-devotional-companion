"""Collect exact legal texts from integrity-pinned archives. Never run package code."""
import base64
import hashlib
import io
import json
import re
import tarfile
import tomllib
import zipfile
from concurrent.futures import ThreadPoolExecutor
from email.parser import BytesParser
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "docs/compliance"
LEGAL = re.compile(r"^(?:licen[cs]e|copying|copyright|notice|third[-_ ]party(?:[-_ ]notices?)?)(?:$|[-._ ].*)", re.I)


def artifacts():
    items = {}
    for app in ("web", "mobile"):
        lock = json.loads((ROOT / f"apps/{app}/package-lock.json").read_bytes())
        for path, p in lock["packages"].items():
            if not path or not p.get("resolved") or not p.get("integrity"):
                continue
            name = p.get("name", path.split("node_modules/")[-1])
            items[p["resolved"]] = (name, p["version"], p["integrity"])
    lock = tomllib.loads((ROOT / "apps/backend/uv.lock").read_text())
    for p in lock["package"]:
        wheels = [w for w in p.get("wheels", []) if "none-any.whl" in w["url"] or
                  ("manylinux" in w["url"] and "x86_64" in w["url"] and
                   ("cp312-" in w["url"] or "-abi3-" in w["url"]))]
        artifact = next(iter(wheels), p.get("sdist"))
        if artifact:
            items[artifact["url"]] = (p["name"], p["version"], artifact["hash"])
    manifest = json.loads((ROOT / "docs/decisions/ephemeris-candidates.json").read_bytes())
    for p in manifest["packages"]:
        items[p["url"]] = (p["name"], p["version"], "sha256:" + p["index_sha256"])
    return sorted(items.items())


def collect(item):
    url, (name, version, integrity) = item
    entry = dict(component=name, version=version, source=url, integrity=integrity, texts={})
    try:
        if urlparse(url).hostname not in {"registry.npmjs.org", "files.pythonhosted.org"}:
            raise ValueError("origin needs review")
        with urlopen(url, timeout=35) as response:
            raw = response.read(90_000_001)
        if len(raw) > 90_000_000:
            raise ValueError("archive exceeds collector bound")
        if ":" in integrity:
            algo, digest = integrity.split(":", 1)
            expected = bytes.fromhex(digest)
        else:
            algo, digest = integrity.split("-", 1)
            expected = base64.b64decode(digest)
        if hashlib.new(algo, raw).digest() != expected:
            raise ValueError("archive digest mismatch")
        archive = io.BytesIO(raw)
        if url.endswith(".whl"):
            z = zipfile.ZipFile(archive)
            members = z.namelist()
            read = z.read
            meta = next(n for n in members if n.endswith(".dist-info/METADATA"))
            m = BytesParser().parsebytes(read(meta))
            entry["license_expression"] = m.get("License-Expression") or ""
            entry["license_classifiers"] = m.get_all("Classifier", [])
            entry["license_classifiers"] = [c for c in entry["license_classifiers"] if c.startswith("License ::")]
        else:
            z = tarfile.open(fileobj=archive)
            members = [m.name for m in z if m.isfile()]
            def read(n):
                return z.extractfile(n).read()
        for n in sorted(members):
            if n.endswith("/") or not LEGAL.match(n.split("/")[-1]):
                continue
            data = read(n)
            key = hashlib.sha256(data).hexdigest()
            (OUT / "texts" / key).write_bytes(data)
            entry["texts"][n] = key
        z.close()
        entry["status"] = "COLLECTED" if entry["texts"] else "NO_MATCHING_TEXT"
    except Exception as exc:
        entry["status"] = type(exc).__name__ + ": " + str(exc)
    return entry


if __name__ == "__main__":
    (OUT / "texts").mkdir(parents=True, exist_ok=True)
    with ThreadPoolExecutor(6) as pool:
        records = list(pool.map(collect, artifacts()))
    (OUT / "archive-evidence.json").write_text(json.dumps(records, indent=2) + "\n", encoding="utf-8")
    print("Archives:", len(records), "with texts:", sum(bool(r["texts"]) for r in records))
