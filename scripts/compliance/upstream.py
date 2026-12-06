"""Recover missing notice evidence only at the exact registry-declared Git revision."""
import hashlib
import json
import re
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from urllib.parse import quote
from urllib.request import urlopen

from collect import OUT


@lru_cache(maxsize=None)
def fetch(url):
    try:
        with urlopen(url,timeout=15) as response:
            data=response.read(2_000_001)
        return data if len(data)<=2_000_000 else None
    except OSError:
        return None


def lookup(record):
    name,version=record["component"],record["version"]
    if record["texts"] or "registry.npmjs.org" not in record["source"]:
        return None
    metadata=fetch("https://registry.npmjs.org/"+quote(name,safe="")+"/"+version)
    if not metadata:
        return None
    p=json.loads(metadata)
    if p.get("dist",{}).get("integrity") != record["integrity"]:
        return None
    repo=p.get("repository") or {}
    if not isinstance(repo,dict):
        return None
    m=re.search(r"github\.com[:/]([\w.-]+)/([\w.-]+)",repo.get("url",""))
    rev=p.get("gitHead") or ""
    if not m or not re.fullmatch("[0-9a-f]{40}",rev):
        return None
    origin=f"https://raw.githubusercontent.com/{m[1]}/{m[2].removesuffix('.git')}/{rev}/"
    texts={}
    for directory in dict.fromkeys([repo.get("directory",""),""]):
        for name in ["LICENSE","LICENSE.md","LICENSE.txt","COPYING","NOTICE","NOTICE.txt"]:
            url=origin+(directory.strip("/")+"/" if directory else "")+name
            data=fetch(url)
            if data:
                h=hashlib.sha256(data).hexdigest()
                (OUT/"texts"/h).write_bytes(data)
                texts[url]=h
    if texts:
        return dict(source=record["source"],revision=rev,texts=texts)


if __name__=="__main__":
    records=json.loads((OUT/"archive-evidence.json").read_bytes())
    with ThreadPoolExecutor(10) as pool:
        found=[r for r in pool.map(lookup,records) if r]
    (OUT/"upstream-evidence.json").write_text(json.dumps(found,indent=2)+"\n",encoding="utf-8")
    print("Additional archive identities with upstream texts:",len(found))
