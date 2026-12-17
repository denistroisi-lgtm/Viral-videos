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

# ---------------- Web-App (PWA) ----------------
# dist/web/ ist ein fertiger Ordner zum Hochladen (z. B. Netlify Drop):
# index.html, manifest.webmanifest, sw.js (offline), Icons, _headers.
import hashlib, shutil, zipfile
from PIL import Image
single = html.replace("{{PWA}}", "")
out.write_text(single, encoding="utf-8")

web = root / "dist" / "web"
if web.exists():
    shutil.rmtree(web)
(web / "icons").mkdir(parents=True)

# Icons aus dem Schirm des PurpleSync-Logos (der Schriftzug wird abgedeckt)
logo = Image.open(root / "assets" / "logo-purplesync.jpg").convert("RGB")
umb = logo.crop((0, 0, 470, 352))
umb.paste((0, 0, 0), (340, 168, 470, 352))
def icon(size, fill):
    im = Image.new("RGB", (size, size), (0, 0, 0))
    w = round(size * fill); h = round(w * umb.height / umb.width)
    im.paste(umb.resize((w, h), Image.LANCZOS), ((size - w) // 2, (size - h) // 2))
    return im
for name, size, fill in [("icon-192.png", 192, .84), ("icon-512.png", 512, .84), ("maskable-512.png", 512, .64), ("apple-touch-icon.png", 180, .80)]:
    icon(size, fill).save(web / "icons" / name, optimize=True)
icon(64, .9).save(web / "favicon.png", optimize=True)

pwa_head = """<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" href="favicon.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Sternenlehre">
<script>
if("serviceWorker" in navigator&&location.protocol.startsWith("http"))addEventListener("load",()=>{navigator.serviceWorker.register("sw.js").catch(()=>{});if(navigator.storage&&navigator.storage.persist)navigator.storage.persist().catch(()=>{})});
</script>"""
web_html = html.replace("{{PWA}}", pwa_head)
(web / "index.html").write_text(web_html, encoding="utf-8")

manifest = {
    "name": "PurpleSync Sternenlehre",
    "short_name": "Sternenlehre",
    "description": "Lernspiel zur Astrologie: Station für Station die Lichtportale wieder entzünden.",
    "lang": "de",
    "id": "./",
    "start_url": "./",
    "scope": "./",
    "display": "standalone",
    "orientation": "portrait",
    "background_color": "#0d0912",
    "theme_color": "#0d0912",
    "icons": [
        {"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "icons/maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}
(web / "manifest.webmanifest").write_text(json.dumps(manifest, ensure_ascii=False, indent=1), encoding="utf-8")

files = ["./", "index.html", "manifest.webmanifest", "favicon.png", "icons/icon-192.png", "icons/icon-512.png", "icons/maskable-512.png", "icons/apple-touch-icon.png"]
ver = hashlib.sha256(web_html.encode()).hexdigest()[:10]
sw = """// Offline-Speicher der Sternenlehre. Die App-Seite kommt online immer frisch vom Server
// (so kommen Updates sofort an) und wird offline aus dem Speicher geladen.
const CACHE="sternenlehre-%s",FILES=%s;
self.addEventListener("install",e=>{e.waitUntil(caches.open(CACHE).then(c=>c.addAll(FILES)).then(()=>self.skipWaiting()))});
self.addEventListener("activate",e=>{e.waitUntil(caches.keys().then(ks=>Promise.all(ks.filter(k=>k.startsWith("sternenlehre-")&&k!==CACHE).map(k=>caches.delete(k)))).then(()=>self.clients.claim()))});
self.addEventListener("fetch",e=>{const r=e.request;if(r.method!=="GET"||new URL(r.url).origin!==location.origin)return;
 if(r.mode==="navigate"){e.respondWith(fetch(r).then(res=>{const c=res.clone();caches.open(CACHE).then(k=>k.put("index.html",c));return res}).catch(()=>caches.match("index.html")));return}
 e.respondWith(caches.match(r,{ignoreSearch:true}).then(hit=>hit||fetch(r)))});
""" % (ver, json.dumps(files))
(web / "sw.js").write_text(sw, encoding="utf-8")
(web / "_headers").write_text("/sw.js\n  Cache-Control: no-cache\n/index.html\n  Cache-Control: no-cache\n/manifest.webmanifest\n  Content-Type: application/manifest+json\n", encoding="utf-8")

z = root / "dist" / "PurpleSync-Sternenlehre-Web.zip"
with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
    for f in sorted(web.rglob("*")):
        if f.is_file():
            zf.write(f, f.relative_to(web))
print(web, "+", z.name, round(z.stat().st_size / 1024), "KB")
