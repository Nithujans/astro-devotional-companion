"""Recover exact-release texts for archive identities left open by the initial audit."""
import base64
import hashlib
import io
import json
import re
import tarfile
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from urllib.parse import quote
from urllib.request import urlopen
from collect import OUT


@lru_cache(maxsize=200)
def get(url):
    with urlopen(url, timeout=15) as response:
        return response.read()


def digest(data):
    value=hashlib.sha256(data).hexdigest()
    (OUT/"texts"/value).write_bytes(data)
    return value


def find(r):
    name, version, source = r["component"], r["version"], r["source"]
    row=dict(component=name,version=version,source=source,texts={},context={},attempts=[])
    try:
        if "files.pythonhosted.org" in source:
            meta=json.loads(get(f"https://pypi.org/pypi/{name}/{version}/json"))
            s=next(p for p in meta["urls"] if p["packagetype"]=="sdist")
            data=get(s["url"])
            assert hashlib.sha256(data).hexdigest()==s["digests"]["sha256"]
            with tarfile.open(fileobj=io.BytesIO(data)) as t:
                for m in t:
                    if m.isfile() and re.fullmatch(r"[^/]+/(?:[a-z0-9.-]+\.LICENSE|LICENSE|COPYING|NOTICE)(?:\.txt|\.md)?",m.name,re.I):
                        row["texts"][s["url"]+"#"+m.name]=digest(t.extractfile(m).read())
            row["attempts"].append("Exact PyPI sdist, SHA-256 checked")
            return row
        meta=json.loads(get("https://registry.npmjs.org/"+quote(name,safe="")+"/"+version))
        assert meta["dist"]["integrity"]==r["integrity"]
        repo=meta.get("repository") or {}
        if isinstance(repo,str):
            repo={"url":repo}
        match=re.search(r"github\.com[:/]([\w.-]+/[\w.-]+)",repo.get("url",""))
        if match:
            slug=match[1].removesuffix(".git")
            revision=meta.get("gitHead") or ""
            tags=[revision] if re.fullmatch("[0-9a-f]{40}",revision) else ["v"+version,version]
            for tag in tags:
                origin=f"https://raw.githubusercontent.com/{slug}/{tag}/"
                # Without registry gitHead, establish identity using the tagged package manifest.
                verified=tag==revision
                dirs=[repo.get("directory",""),"", "packages/"+name.split("/")[-1]]
                for loc in dict.fromkeys(dirs):
                    if verified: break
                    try:
                        p=json.loads(get(origin+(loc+"/" if loc else "")+"package.json"))
                        verified=(p.get("name"),p.get("version"))==(name,version)
                    except (ValueError,OSError): pass
                row["attempts"].append(f"{slug}@{tag}: "+("identity matched" if verified else "package identity unconfirmed"))
                for file in ["LICENSE","LICENSE.md","LICENSE.txt","LICENSE-MIT","LICENSE-MIT.txt","LICENSE-MIT.md","license","LICENSE.BSD","license.md","license.txt","licence.txt","LICENSE-APACHE","LICENSE-APACHE.txt","NOTICE"]:
                    if not verified and not name.startswith("@next/"): break
                    try: data=get(origin+file)
                    except OSError: continue
                    if data and len(data)<500000:
                        (row["texts"] if verified else row["context"])[origin+file]=digest(data)
                if row["texts"] or row["context"]: break
        if not row["texts"]:
            data=get(source)
            alg,h=r["integrity"].split("-",1)
            assert hashlib.new(alg,data).digest()==base64.b64decode(h)
            with tarfile.open(fileobj=io.BytesIO(data)) as t:
                for m in t:
                    if not m.isfile() or not re.fullmatch(r"package/(readme(?:\.\w+)?|package\.json)",m.name,re.I): continue
                    body=t.extractfile(m).read()
                    grant=re.search(br"(?im)^.*permission is hereby granted,? free of charge",body)
                    end=re.search(br"(?is)other dealings in the software\.",body[grant.start():]) if grant else None
                    if end:
                        start=body.lower().rfind(b"copyright",0,grant.start())
                        row["texts"][source+"#"+m.name]=digest(body[start if start>=0 else grant.start():grant.start()+end.end()])
            row["attempts"].append("Registry archive verified; README/metadata checked for embedded MIT grant")
    except Exception as e:
        row["attempts"].append(type(e).__name__+": "+str(e))
    return row


if __name__=="__main__":
    initial=json.loads((OUT/"archive-evidence.json").read_bytes())
    upstream={r["source"] for r in json.loads((OUT/"upstream-evidence.json").read_bytes())}
    targets=[r for r in initial if not r["texts"] and r["source"] not in upstream]
    with ThreadPoolExecutor(12) as pool:
        results=list(pool.map(find,targets))
    (OUT/"triage-evidence.json").write_text(json.dumps(results,indent=2)+"\n",encoding="utf-8")
    print(len(results),"reviewed,",sum(bool(r["texts"]) for r in results),"with exact-release texts")
