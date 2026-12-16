#!/usr/bin/env python3
"""Baut die verteilbare Einzeldatei: bettet Logo und Schrift als Base64 ein."""
import base64, pathlib
root = pathlib.Path(__file__).parent
b64 = lambda f: base64.b64encode((root / "assets" / f).read_bytes()).decode()
html = (root / "src" / "index.html").read_text(encoding="utf-8")
html = html.replace("{{LOGO}}", b64("logo-900.png")).replace("{{FONT_REG}}", b64("regular.woff2")).replace("{{FONT_IT}}", b64("italic.woff2"))
out = root / "dist" / "PurpleSync-Sternenlehre.html"
out.write_text(html, encoding="utf-8")
print(out, round(out.stat().st_size / 1024), "KB")
