"""Snapshot local image IDs, installed package DBs, and actual image legal notices."""
import io
import json
import subprocess
import tarfile
import hashlib

from collect import OUT


def docker(*args):
    return subprocess.check_output(["docker", *args])


result = []
for image in ["astro-dev-web:latest", "astro-dev-backend:latest", "postgres:16-alpine", "redis:7-alpine"]:
    meta = json.loads(docker("image","inspect",image))[0]
    def run(cmd):
        return docker("run","--rm","--pull","never","--network","none","--read-only","--entrypoint","sh",
                      meta["Id"],"-ec",cmd)
    packages = []
    if image.endswith("alpine"):
        for record in run("cat /lib/apk/db/installed").decode().split("\n\n"):
            values = dict(line.split(":",1) for line in record.splitlines() if ":" in line)
            if "P" in values:
                packages.append([values["P"],values["V"],values.get("L","")])
        files = "/usr/share/licenses"
    else:
        for line in run("dpkg-query -W -f='${binary:Package}|${Version}|${db:Status-Status}\\n'").decode().splitlines():
            name, version, state = line.split("|")
            if state=="installed":
                packages.append([name,version,""])
        files = "/usr/share/doc /usr/local/share/doc"
    extra = []
    if image.startswith("astro-dev-web"):
        files += " /web"
        extra = run("find /web/.next/static /web/public -type f | sort").decode().splitlines()
    if image.startswith("astro-dev-backend"):
        files += " /backend/.venv"
        extra = json.loads(run("""/backend/.venv/bin/python -c 'import importlib.metadata as m,json; print(json.dumps(sorted((d.metadata["Name"],d.version) for d in m.distributions())))'"""))
    # Stream legal files only; skip absent optional documentation roots.
    listing = "find "+files+" -type f \\( -iname copyright -o -iname 'license*' -o -iname 'licence*' -o -iname 'copying*' -o -iname 'notice*' \\) -print 2>/dev/null"
    present = run(listing+" || true")
    tar = run(listing+" | tar -cf - -T -") if present.strip() else bytes(10240)
    texts = {}
    with tarfile.open(fileobj=io.BytesIO(tar)) as archive:
        for m in archive:
            data=archive.extractfile(m).read()
            key=hashlib.sha256(data).hexdigest()
            (OUT/"texts"/key).write_bytes(data)
            texts[m.name]=key
    if image.startswith("redis:"):
        extra = [run("redis-server --version").decode().strip()]
    if image.startswith("postgres:"):
        extra = [run("postgres --version").decode().strip()]
    result.append(dict(image=image,id=meta["Id"],created=meta["Created"],packages=sorted(packages),
                       texts=texts,artifact_contents=extra))
(OUT/"image-evidence.json").write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
print([(r["image"],len(r["packages"]),len(r["texts"])) for r in result])
