#!/usr/bin/env python3
"""Lädt per Link freigegebene Drive-Dateien (IDs) nach raw/ – kostenlos, ohne Login.

  python3 tools/fetch_drive.py raw/ <file_id>[=name.mp4] ...
"""
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

BASE = "https://drive.usercontent.google.com/download"


def fetch(file_id, dest_dir, name=None):
    url = f"{BASE}?id={file_id}&export=download&confirm=t"
    with urllib.request.urlopen(url) as r:
        ctype = r.headers.get("Content-Type", "")
        if "text/html" in ctype:  # Warnseite (z. B. kein Zugriff) statt Datei
            html = r.read().decode("utf-8", "ignore")
            uuid = re.search(r'name="uuid" value="([^"]+)"', html)
            if not uuid:
                raise RuntimeError(f"{file_id}: kein Zugriff – ist die Datei 'Jeder mit dem Link' freigegeben?")
            url += "&uuid=" + uuid.group(1)
            r = urllib.request.urlopen(url)
        if not name:
            cd = r.headers.get("Content-Disposition", "")
            m = re.search(r"filename\*=UTF-8''([^;]+)", cd) or re.search(r'filename="(.+)"', cd)
            name = urllib.parse.unquote(m.group(1)) if m else ""
        name = re.sub(r'^Kopie von\s*', "", name)
        name = re.sub(r'[^\w.\-]+', "_", name).strip("_.") or file_id
        if not Path(name).suffix:
            name += ".mp4"
        out = Path(dest_dir) / Path(name).name
        total = int(r.headers.get("Content-Length", 0))
        done = 0
        with open(out, "wb") as f:
            while chunk := r.read(1 << 20):
                f.write(chunk)
                done += len(chunk)
                if total:
                    print(f"\r  {out.name}: {done * 100 // total}%", end="", flush=True)
        print(f"\r  ✓ {out} ({done / 1e6:.1f} MB)")
        return out


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    dest = Path(sys.argv[1])
    dest.mkdir(parents=True, exist_ok=True)
    for arg in sys.argv[2:]:
        fid, _, nm = arg.partition("=")
        fetch(fid, dest, nm or None)
