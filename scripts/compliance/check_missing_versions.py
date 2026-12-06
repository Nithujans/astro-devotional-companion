"""Supplement the exact-version evidence with publisher tag and declaration checks."""
import hashlib, json, re
from pathlib import Path
from urllib.parse import quote
from urllib.request import urlopen
from urllib.error import HTTPError
from datetime import datetime, timezone

base=Path("docs/compliance/legal-texts")
for f in sorted(base.rglob("record.json")):
    r=json.loads(f.read_bytes())
    name,v=r["package"],r["version"]
    info={"retrieved":datetime.now(timezone.utc).date().isoformat(),"requests":[]}
    def get(url):
        info["requests"].append(url)
        with urlopen(url,timeout=15) as resp:
            return json.load(resp)
    try:
        meta=get("https://registry.npmjs.org/"+quote(name,safe=""))
        vs=sorted((x for x in meta["versions"] if x in meta["time"] and re.fullmatch(r"\d+\.\d+\.\d+",x)),key=lambda x:meta["time"][x])
        i=vs.index(v)
        info["adjacent_stable_declarations"]={x:meta["versions"][x].get("license",meta["versions"][x].get("licenses")) for x in vs[max(0,i-1):i+2]}
        repo=r.get("repository") or {}
        slug=re.search(r"github\.com[:/]([\w.-]+/[\w.-]+)",repo.get("url",""))
        if slug:
            slug=slug[1].removesuffix(".git")
            info["upstream_manifests"]=[]
            for ref in dict.fromkeys(filter(None,[r["gitHead"],"v"+v,v])):
                d=repo.get("directory","packages/types" if name=="@humanfs/types" else "")
                path=(d+"/" if d else "")+"package.json"
                u=f"https://raw.githubusercontent.com/{slug}/{ref}/{path}"
                try: m=get(u)
                except HTTPError as err:
                    if err.code==404:continue
                    raise
                info["upstream_manifests"].append({"url":u,"name":m.get("name"),"version":m.get("version"),"license":m.get("license")})
                if m.get("name")==name and m.get("version")==v:break
    except Exception as err:info["limitation"]=str(err)
    f.with_name("version-check.json").write_text(json.dumps(info,indent=2)+"\n")
    for item in r["collected"]:
        assert hashlib.sha256(f.with_name(item["sha256"]+".txt").read_bytes()).hexdigest()==item["sha256"]
    print(name,info.get("adjacent_stable_declarations"),[(m["name"],m["version"]) for m in info.get("upstream_manifests",[])],info.get("limitation",""),flush=True)
