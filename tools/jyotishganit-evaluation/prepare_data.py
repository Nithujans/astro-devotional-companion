"""Retrieve the exact evaluation inputs without installing a calculation engine."""

import hashlib
import json
import os
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent
SOURCES = [
    ("de421.bsp", "https://ssd.jpl.nasa.gov/ftp/eph/planets/bsp/de421.bsp",
     "a20a7139da04cbc462454634918e9a9ca69127044e2cc9d4f9c16e238d2deedc"),
    ("hip_main.dat", "https://vizier.cfa.harvard.edu/vizier/ftp/cats/1/239/hip_main.dat",
     "58ceabb104d647160d9437ce6e513a02a036bb4ad9f8879a5a22fd52943616e0"),
    ("sefstars.txt", "https://raw.githubusercontent.com/aloistr/swisseph/master/ephe/sefstars.txt",
     "a9e3fbc1ac121f36458e2829848b41913d5d13b90c2b8c905bfb3811cea55599"),
]


if __name__ == "__main__":
    directory = ROOT / "data"
    directory.mkdir(exist_ok=True)
    records = []
    for name, url, expected in SOURCES:
        path = directory / name
        if not path.exists():
            subprocess.run([
                "curl.exe" if os.name == "nt" else "curl",
                "--proto", "=https", "--proto-redir", "=https", "-fLsS",
                "--connect-timeout", "15", "--max-time", "150", "-o", str(path), url,
            ], check=True)
        data = path.read_bytes()
        actual = hashlib.sha256(data).hexdigest()
        if actual != expected:
            raise ValueError(f"Snapshot changed for {name}: {actual}. Review before regenerating expectations.")
        records.append({"file": name, "url": url, "bytes": len(data), "sha256": actual})
    (ROOT / "data-provenance.json").write_text(json.dumps(records, indent=2) + "\n")
    print("PASS: all three evaluation data snapshots match the recorded local SHA-256 values.")
