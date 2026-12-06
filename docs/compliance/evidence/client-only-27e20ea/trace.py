import hashlib, json, re, sys
from pathlib import Path
root = Path(sys.argv[1])
out = Path(__file__).resolve().parent
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def sources(m):
    yield from m.get("sources", [])
    for section in m.get("sections", []):
        yield from sources(section.get("map", {}))
rows = []
for scope, folder in (("browser","static/chunks"),("server","server")):
    for js in sorted((root/folder).rglob("*.js")):
        mp = Path(str(js)+".map")
        match = [s for s in sources(json.loads(mp.read_bytes())) if re.search(r"(?:^|/)node_modules/client-only/", s.replace(chr(92),"/"))] if mp.exists() else []
        rows.append(dict(scope=scope,chunk=js.relative_to(root).as_posix(),sha256=digest(js),map_sha256=digest(mp) if mp.exists() else None,matched_sources=match,result="FOUND" if match else "UNVERIFIED"))
for nft in sorted(root.rglob("*.nft.json")):
    hits=[f for f in json.loads(nft.read_bytes()).get("files",[]) if "/node_modules/client-only/" in "/"+f.replace(chr(92),"/")]
    if hits:
        rows.append(dict(scope="server deployment file trace",trace=nft.relative_to(root).as_posix(),sha256=digest(nft),files=hits,result="FOUND"))
for f in sorted((root/"standalone/node_modules/client-only").glob("*")):
    if f.is_file():
        rows.append(dict(scope="server standalone file",file=f.relative_to(root).as_posix(),sha256=digest(f),result="FOUND"))
print(json.dumps(rows,indent=2))
