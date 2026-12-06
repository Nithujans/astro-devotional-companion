"""Run from repository root: python -B scripts/compliance/collect_missing_texts.py"""
import base64
import hashlib
import io
import json
import re
import tarfile
from pathlib import Path
from datetime import datetime, timezone
from urllib.error import HTTPError
from urllib.parse import quote, urlparse
from urllib.request import Request, urlopen

base = Path("docs/compliance")
dest = base / "legal-texts"
date = datetime.now(timezone.utc).date().isoformat()
rows = json.loads((base / "triage-evidence.json").read_bytes())
locks = {}
for app in ("mobile", "web"):
    for entry in json.loads(Path(f"apps/{app}/package-lock.json").read_bytes())["packages"].values():
        if "resolved" in entry:
            locks[entry["resolved"]] = entry.get("integrity")
pattern = re.compile(r"(?:^|[._-])((?:un)?licen[cs]es?|copying|copyright|notices?|authors?|patents?|third.party)(?:$|[._-])", re.I)

def collect(row):
    name, v, archive = (row[k] for k in ("component", "version", "source"))
    folder = dest / "npm" / (name + "@" + v)
    folder.mkdir(parents=True, exist_ok=True)
    result = dict(package=name, version=v, ecosystem="npm", date=date, integrity=locks[archive], archive=archive, requests=[], classification="UNVERIFIED", collected=[], matches=[])
    def get(url):
        result["requests"].append(url)
        with urlopen(Request(url, headers={"User-Agent":"ASTRO-evidence"}), timeout=25) as response:
            return response.read()
    def save(data, url, revision, path):
        sha = hashlib.sha256(data).hexdigest()
        file = folder / (sha + ".txt")
        file.write_bytes(data)
        info = dict(source=url, revision=revision, path=path, retrieved=date, sha256=sha)
        file.with_suffix(".source.json").write_text(json.dumps(info, indent=2))
        result["collected"].append(info)
    try:
        meta = json.loads(get("https://registry.npmjs.org/"+quote(name,safe="")+"/"+v))
        result.update(registry_license=meta.get("license"), repository=meta.get("repository"), homepage=meta.get("homepage"), gitHead=meta.get("gitHead"))
        blob=get(archive)
        alg, encoded=locks[archive].split("-",1)
        if hashlib.new(alg,blob).digest()!=base64.b64decode(encoded): raise ValueError("lock integrity mismatch")
        with tarfile.open(fileobj=io.BytesIO(blob)) as tar:
            pkg=json.load(tar.extractfile("package/package.json"))
            if (pkg["name"],pkg["version"])!=(name,v): raise ValueError("archive identity mismatch")
            result["package_license"]=pkg.get("license",pkg.get("licenses"))
            result["archive_checked"]=True
            for m in tar:
                if m.isfile() and pattern.search(Path(m.name).name):
                    result["matches"].append(m.name)
                    save(tar.extractfile(m).read(),archive,v,m.name)
            if name=="esrecurse":
                path="package/esrecurse.js"
                code=tar.extractfile(path).read()
                header=code[:code.index(b"*/")+2]
                if header.startswith(b"/*") and b"Redistribution and use" in header and b"THIS SOFTWARE" in header:
                    save(header,archive,v,path+" (opening comment)")
        if result["collected"]:
            result["classification"]="COLLECTED FROM ARCHIVE"
            return
        repo=meta.get("repository") or {}
        if isinstance(repo,str): repo={"url":repo}
        match=re.search(r"github\.com[:/]([\w.-]+/[\w.-]+)",repo.get("url",""))
        if not match:
            result.update(classification="NOT AVAILABLE" if not repo else "UNVERIFIED", reason="No registry-named GitHub repository", proposed_exception=dict(approver="",date=date,checked="See requests and archive metadata"))
            return
        slug=match[1].removesuffix(".git")
        for ref in filter(None,[meta.get("gitHead"),"v"+v,v,name+"@"+v]):
            api="https://api.github.com/repos/"+slug
            try: tree=json.loads(get(api+"/git/trees/"+quote(ref,safe="")+"?recursive=1"))
            except HTTPError as err:
                if err.code==404: continue
                raise
            if tree.get("truncated"): raise ValueError("repository tree truncated")
            paths={e["path"] for e in tree["tree"] if e["type"]=="blob"}
            root="https://raw.githubusercontent.com/"+slug+"/"+ref+"/"
            dirs=list(dict.fromkeys([repo.get("directory",""),"packages/"+name.split("/")[-1],""]))
            for d in dirs:
                prefix=d+"/" if d else ""
                if prefix+"package.json" not in paths: continue
                identity=json.loads(get(root+prefix+"package.json"))
                if (identity.get("name"),identity.get("version"))!=(name,v): continue
                result.update(verified_ref=ref,identity_path=prefix+"package.json",upstream_declaration=identity.get("license"))
                for path in sorted(paths):
                    if str(Path(path).parent) not in {d or "."}: continue
                    if re.match(r"^((?:un)?licen[cs]e|copying)(?:$|[._-])",Path(path).name,re.I):
                        data=get(root+path)
                        save(data,root+path,ref,path)
                if result["collected"]:
                    result["classification"]="COLLECTED FROM UPSTREAM"
                    return
            if result.get("verified_ref"): break
        result["reason"]="No exact package manifest and package-scoped licence pair verified at attempted revisions"
    except Exception as err:
        result["reason"]=str(err)
    finally:
        (folder/"record.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
        print(name,v,result["classification"],result.get("reason",""),flush=True)

if __name__=="__main__":
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(3) as pool:
        import sys
        list(pool.map(collect,[r for r in rows if not r["texts"] and (len(sys.argv)==1 or r["component"] in sys.argv[1:])]))
