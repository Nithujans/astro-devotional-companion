"""Compare installed MPL npm package members with integrity-verified release bytes."""
import base64
import hashlib
import io
import json
import tarfile
from pathlib import PurePosixPath
from urllib.request import urlopen

from collect import ROOT, OUT

results=[]
for app in ["mobile","web"]:
    root=ROOT/"apps"/app
    packages=json.loads((root/"package-lock.json").read_bytes())["packages"]
    for location,p in packages.items():
        if "MPL-" not in (p.get("license") or ""):
            continue
        base=root/location
        result=dict(app=app,location=location,version=p["version"],status="NOT_INSTALLED_ON_AUDIT_HOST")
        if base.is_dir():
            raw=urlopen(p["resolved"],timeout=30).read()
            algorithm,h=p["integrity"].split("-",1)
            assert hashlib.new(algorithm,raw).digest()==base64.b64decode(h)
            with tarfile.open(fileobj=io.BytesIO(raw)) as archive:
                members={}
                for m in archive:
                    if m.isfile():
                        relative=PurePosixPath(m.name).relative_to("package")
                        if ".." in relative.parts:
                            raise ValueError("invalid archive member")
                        members[str(relative)]=hashlib.sha256(archive.extractfile(m).read()).hexdigest()
            actual={f.relative_to(base).as_posix():hashlib.sha256(f.read_bytes()).hexdigest()
                    for f in base.rglob("*") if f.is_file() and "node_modules" not in f.relative_to(base).parts}
            differences=sorted(k for k in set(members)|set(actual) if members.get(k)!=actual.get(k))
            result.update(status="BYTE_IDENTICAL" if not differences else "DIFFERENCES_REQUIRE_REVIEW",
                          checked_files=len(members),differences=differences)
        results.append(result)
(OUT/"mpl-evidence.json").write_text(json.dumps(results,indent=2)+"\n",encoding="utf-8")
print([(r["location"],r["status"]) for r in results if not r["status"].startswith("NOT_INSTALLED")])
