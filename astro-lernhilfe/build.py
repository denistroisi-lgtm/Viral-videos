#!/usr/bin/env python3
"""Baut die verteilbare Einzeldatei: bettet Logo, Schrift und (falls vorhanden) die Götterbilder als Base64 ein.

Götterbilder: assets/goetter/<name>.(jpg|jpeg|png|webp) mit name aus
hermes, merkur, sonne, saturn, mars, mond, venus, jupiter.
Sie werden auf 640x800 (4:5) zugeschnitten und als WebP komprimiert.
Fehlt ein Bild, zeigt die App die gezeichnete Ersatzfigur.
"""
import base64, io, json, pathlib
root = pathlib.Path(__file__).parent
b64 = lambda f: base64.b64encode((root / "assets" / f).read_bytes()).decode()

def gods():
    out = {}
    d = root / "assets" / "goetter"
    if not d.is_dir():
        return out
    from PIL import Image, ImageOps
    for key in ["hermes", "merkur", "sonne", "saturn", "mars", "mond", "venus", "jupiter"]:
        src = next((p for ext in ("webp", "jpg", "jpeg", "png") for p in [d / f"{key}.{ext}"] if p.exists()), None)
        if not src:
            continue
        im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
        im = ImageOps.fit(im, (640, 800), Image.LANCZOS, centering=(0.5, 0.35))
        buf = io.BytesIO()
        im.save(buf, "WEBP", quality=78, method=6)
        out[key] = "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()
        print(f"  Bild {key}: {round(len(buf.getvalue())/1024)} KB")
    return out

html = (root / "src" / "index.html").read_text(encoding="utf-8")
html = html.replace("{{LOGO}}", b64("logo-900.png")).replace("{{FONT_REG}}", b64("regular.woff2")).replace("{{FONT_IT}}", b64("italic.woff2"))
html = html.replace("{{GODS}}", json.dumps(gods()))
from datetime import datetime
from zoneinfo import ZoneInfo
html = html.replace("{{BUILD_DATE}}", datetime.now(ZoneInfo("Europe/Berlin")).strftime("%d.%m.%Y"))
out = root / "dist" / "PurpleSync-Sternenlehre.html"
out.write_text(html, encoding="utf-8")
print(out, round(out.stat().st_size / 1024), "KB")
