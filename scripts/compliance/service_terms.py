"""Download version-specific service legal texts without running service software."""
import hashlib
import json
from urllib.request import urlopen
from collect import OUT

services = {
    "Redis 7.4.12": ["https://raw.githubusercontent.com/redis/redis/7.4.12/" + n
                     for n in ["COPYING", "LICENSE.txt", "licenses/RSALv2.txt", "licenses/SSPLv1.txt"]],
    "PostgreSQL 16.16": ["https://raw.githubusercontent.com/postgres/postgres/REL_16_16/COPYRIGHT"],
}
records = {}
for service, urls in services.items():
    texts={}
    for url in urls:
        try:
            data=urlopen(url,timeout=20).read()
        except OSError:
            continue
        h=hashlib.sha256(data).hexdigest()
        (OUT/"texts"/h).write_bytes(data)
        texts[url]=h
    records[service]=texts
(OUT/"service-terms.json").write_text(json.dumps(records,indent=2)+"\n",encoding="utf-8")
print(records)
