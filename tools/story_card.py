#!/usr/bin/env python3
"""Story-Bild 9:16: Text oben auf warmem Dunkelton, Foto darunter mit weichem Übergang.

  python3 tools/story_card.py <foto> <ausgabe.jpg> <zeilen.json>
zeilen.json: [[["TEXT", "w"|"r"|"emoji"], ...], ...]  – eine Liste pro Zeile, [] = Absatz.
Nur Farb-/Belichtungskorrektur fürs ganze Bild, keine Retusche.
"""
import json, sys
from PIL import Image, ImageOps, ImageEnhance, ImageDraw, ImageFont

W, H, SP, TOP = 1080, 1920, 3, 270
OFF, RED, BG = (242, 237, 228), (158, 42, 43), (18, 14, 10)
F = ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 58)
EF = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)


def emoji(t, h=64):
    im = Image.new("RGBA", (130 * len(t) + 40, 140), (0, 0, 0, 0))
    x = 0
    for c in t:  # einzeln setzen, mit kleinem Abstand
        ImageDraw.Draw(im).text((x, 0), c, font=EF, embedded_color=True)
        x += 130
    im = im.crop(im.getbbox())
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)


def main(photo, out, spec, fixed_y0=None):
    lines = json.load(open(spec, encoding="utf-8"))
    y_end = TOP + sum(76 if ln else 34 for ln in lines)
    y0 = int(fixed_y0) if fixed_y0 else max(700, int(y_end + 40))
    img = ImageOps.exif_transpose(Image.open(photo)).convert("RGB")
    img = img.resize((W, int(img.height * W / img.width)), Image.LANCZOS)
    img = ImageEnhance.Color(img).enhance(0.92)
    r, g, b = img.split()
    img = Image.merge("RGB", (r.point(lambda v: min(255, int(v * 1.03))), g, b.point(lambda v: int(v * 0.97))))
    bg = Image.new("RGB", (W, H), BG)
    bg.paste(img, (0, y0))
    grad = Image.new("L", (W, 300))
    for y in range(300):
        ImageDraw.Draw(grad).line([(0, y), (W, y)], fill=int(255 * (1 - y / 300) ** 1.6))
    bg.paste(Image.new("RGB", (W, 300), BG), (0, y0), grad)
    d = ImageDraw.Draw(bg)
    tw = lambda t: sum(F.getlength(c) + SP for c in t) - SP
    bb = F.getbbox("A")
    y = max(TOP, y0 - 110 - (y_end - TOP))  # kurzer Text rückt näher ans Foto
    for ln in lines:
        if not ln:
            y += 34
            continue
        parts = [(emoji(t), None) if k == "emoji" else (t, RED if k == "r" else OFF) for t, k in ln]
        widths = [p.width + 14 if col is None else tw(p) + SP for p, col in parts]
        x = (W - sum(widths)) / 2
        for (p, col), w in zip(parts, widths):
            if col is None:
                bg.paste(p, (int(x + 10), int(y + (bb[1] + bb[3]) / 2 - p.height / 2)), p)
            else:
                for c in p:
                    d.text((x, y), c, font=F, fill=col)
                    x += F.getlength(c) + SP
                continue
            x += w
        y += 76
    bg.save(out, quality=95)


if __name__ == "__main__":
    main(*sys.argv[1:5])  # optional 4.: feste Foto-Position (für Slideshows)
