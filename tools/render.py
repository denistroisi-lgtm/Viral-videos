#!/usr/bin/env python3
"""Schritt 2 + 3: Rendert einen freigegebenen Clip aus einer Schnittliste (clip.json).

  python3 tools/render.py work/<name>/clip01.json --stage rough   # Rohschnitt zur Freigabe
  python3 tools/render.py work/<name>/clip01.json --stage final   # nach Freigabe: Untertitel, Farbe, Ton

clip.json (alles, was hineinkommt, ist von dir freigegeben):
{
  "source": "source.mp4",                 # Arbeitskopie, relativ zur JSON-Datei
  "segments": [[12.40, 31.85, 1.0], [32.30, 58.10, 1.06]],  # behaltene Bereiche [+ Punch-in-Faktor] (aus plan_clip.py)
  "headline": "wörtliches Zitat",         # optional, nur freigegeben: Schlagzeile oben während des ganzen Clips
  "corrections": {"43": "Leid"},          # optional: Wortindex → geprüfter Wortlaut (Erkennungsfehler)
  "reframe": {"mode": "crop", "x": 0.5},  # crop: Bildausschnitt (x = 0 links … 1 rechts) | pad: ganzes Bild, ruhiger Rand
  "captions": true,
  "keywords": {"12.9": "Logos"},          # max. 1 Schlüsselwort pro Satz: Wort-Startzeit → Wort (dunkelrot)
  "keyword_color": "#E35D52",             # optional: hellere Farbe für Schlüsselwörter (Standard #9E2A2B)
  "cover": {"time": 20.0, "text": "wörtliches Zitat"},  # Quellzeit des Standbilds; optional, nur freigegeben
  "music": null                           # Standard: keine Musik. Nur freigegeben:
                                          # {"file": "pad.wav", "gain_db": -22} (z. B. aus make_pad.py),
                                          # liegt leise unter der Stimme und weicht ihr aus (Ducking)
}
Kein Köder-Text, kein CTA, keine Effekte. Schlagzeile und Titelbild-Text nur als wörtliches Zitat.
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

W, H, FPS = 1080, 1920, 30
FONT_NAME = "Inter Medium"   # Variante 3: Versalien, weiter Buchstabenabstand, weicher Schatten
FONT_FILE = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
FONT_SIZE, LETTER_SPACING = 58, 4
HEAD_FONT, HEAD_SIZE, HEAD_SPACING = "Inter SemiBold", 64, 3
OFFWHITE = "&H00E4EDF2&"   # #F2EDE4 (ASS: BGR)
DARKRED = "&H002B2A9E&"    # #9E2A2B (tiefes Rot, auf dunklem Bild noch lesbar)
SAFE_TOP, SAFE_BOTTOM = 250, 350
# warm, erdig, Sättigung leicht zurück – für das ganze Bild, keine Retusche
GRADE = "eq=saturation=0.90:contrast=1.02:gamma=1.0,colorbalance=rs=0.03:gs=0.01:bs=-0.03:rm=0.02:bm=-0.02"


def run(cmd):
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode:
        sys.exit(r.stderr.decode()[-1500:])
    return r


def reframe_filter(rf):
    if rf.get("mode") == "track":  # bereits per track_face.py auf 1080×1920 gebracht
        return f"scale={W}:{H},setsar=1"
    if rf.get("mode", "crop") == "pad":
        # ganzes Bild, ruhiger erdiger Rand statt Blur-Effekt
        return (f"scale={W}:{H}:force_original_aspect_ratio=decrease,"
                f"pad={W}:{H}:(ow-iw)/2:(oh-ih)/2:color=0x1c1915,setsar=1")
    x = float(rf.get("x", 0.5))
    return (f"scale={W}:{H}:force_original_aspect_ratio=increase,"
            f"crop={W}:{H}:(iw-{W})*{x}:(ih-{H})/2,setsar=1")


def gradient_png(path):
    """Sanfter dunkler Verlauf oben/unten (keine Box): macht Schrift auf heller Haut/Kleidung lesbar."""
    if path.exists():
        return path
    import numpy as np
    from PIL import Image
    y = np.arange(H, dtype=np.float32)

    def smooth(t):
        t = np.clip(t, 0, 1)
        return t * t * (3 - 2 * t)
    alpha = 0.55 * smooth((760 - y) / 760) + 0.50 * smooth((y - 1150) / (H - 1150))
    img = np.zeros((H, W, 4), np.uint8)
    img[..., :3] = (18, 14, 10)  # warmes Fast-Schwarz statt kaltem Grau
    img[..., 3] = (alpha[:, None] * 255).astype(np.uint8)
    Image.fromarray(img, "RGBA").save(path)
    return path


def ts(t):
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


def norm_w(w):
    return "".join(c for c in w.lower() if c.isalpha())


def ass_color(hexcol):
    """#RRGGBB → ASS-Farbe &H00BBGGRR&"""
    h = hexcol.lstrip("#")
    return f"&H00{h[4:6]}{h[2:4]}{h[0:2]}&".upper()


def build_ass(words, segments, keywords, path, headline="", total=0.0, captions=True, kwcolor=DARKRED):
    """Wörtliche Untertitel auf der neuen Zeitachse, max. 2 Zeilen, ruhiges Ein-/Ausblenden."""
    # Wörter in behaltenen Bereichen auf Ausgabezeit abbilden
    # Jedes Wort genau einmal: dem Abschnitt mit der größten Überlappung zuordnen (Whisper dehnt
    # Wortgrenzen manchmal über Pausen – sonst fielen Wörter an Schnittstellen aus den Untertiteln)
    out, offsets, acc = [], [], 0.0
    for s, e in segments:
        offsets.append(acc); acc += e - s
    for w in (words if captions else []):
        if w["filler"] or not w["w"]:
            continue
        ov = [min(e, w["e"]) - max(s, w["s"]) for s, e in segments]
        k = max(range(len(segments)), key=lambda i: ov[i]) if segments else -1
        if k < 0 or ov[k] <= 0:
            continue
        s, e = segments[k]
        out.append({**w, "ts": max(w["s"], s) - s + offsets[k], "te": min(w["e"], e) - s + offsets[k]})
    out.sort(key=lambda x: x["ts"])
    kw = {round(float(k), 1): v for k, v in (keywords or {}).items()}
    if out:  # Clip beginnt mit Satzanfang → erstes Wort groß (Schreibweise, nicht Inhalt)
        out[0] = {**out[0], "w": out[0]["w"][:1].upper() + out[0]["w"][1:]}

    events = []
    maxchars = 24  # Versalien, Größe 58, Abstand 4 → ≈ 82 % Bildbreite
    CONJ = {"und", "oder", "aber", "dass", "weil", "denn", "sondern", "wenn", "als", "ob"}
    PREP = {"hinter", "in", "im", "aus", "mit", "von", "vom", "zu", "zum", "zur", "über", "unter",
            "vor", "nach", "bei", "durch", "für", "gegen", "ohne", "um", "auf", "an", "am"}

    def length(ws):
        return sum(len(x["w"]) + 1 for x in ws) - 1 if ws else 0

    def styled(w):
        k = kw.get(round(w["s"], 1))
        if k and k.strip(".,!?") in w["w"]:
            return f"{{\\c{kwcolor}}}{w['w'].upper()}{{\\c{OFFWHITE}}}"
        return w["w"].upper()

    # 1) Sinneinheiten: Umbruch nach Satzzeichen, vor Konjunktionen, bei Sprechpausen
    phrases, cur = [], []
    for i, w in enumerate(out):
        if cur and norm_w(w["w"]) in CONJ:
            phrases.append(cur); cur = []
        cur.append(w)
        gap = out[i + 1]["ts"] - w["te"] if i + 1 < len(out) else 9
        if w["w"].endswith((".", "?", "!", ",", ";", ":", "–")) or gap > 0.6:
            phrases.append(cur); cur = []
    if cur:
        phrases.append(cur)

    def layout(ws, bounds):
        """Beste Aufteilung auf 1–2 Zeilen; bevorzugt Sinngrenzen, sonst ausgeglichen."""
        if length(ws) <= maxchars:
            return [ws]
        best = None
        for k in range(1, len(ws)):
            l1, l2 = length(ws[:k]), length(ws[k:])
            if l1 > maxchars or l2 > maxchars:
                continue
            cost = max(l1, l2) - (8 if k in bounds else 0)
            if best is None or cost < best[0]:
                best = (cost, k)
        return None if best is None else [ws[:best[1]], ws[best[1]:]]

    # 2) Sinneinheiten zu Blöcken (max. 2 Zeilen) packen; Satzende/Pause beendet den Block
    blocks, blk, bounds = [], [], set()
    for ph in phrases:
        if blk and length(blk) <= maxchars and layout(blk + ph, bounds | {len(blk)}) is not None:
            bounds.add(len(blk)); blk += ph
        else:
            if blk:
                blocks.append((blk, bounds))
            blk, bounds = [], set()
            rest = ph
            while layout(rest, set()) is None:  # überlange Einheit teilen, bevorzugt vor Präpositionen
                fit = max(k for k in range(1, len(rest)) if layout(rest[:k], set()) is not None)
                soft = [k for k in range(2, fit + 1) if norm_w(rest[k]["w"]) in PREP | CONJ]
                k = soft[-1] if soft and soft[-1] >= fit - 3 else fit
                blocks.append((rest[:k], set())); rest = rest[k:]
            blk, bounds = rest, set()
        last = blk[-1]
        nxt = out.index(last) + 1
        gap = out[nxt]["ts"] - last["te"] if nxt < len(out) else 9
        if last["w"].endswith((".", "?", "!")) or gap > 0.6:
            blocks.append((blk, bounds)); blk, bounds = [], set()
    if blk:
        blocks.append((blk, bounds))

    for ws, bd in blocks:
        lines = layout(ws, bd)
        text = "\\N".join(" ".join(styled(w) for w in ln) for ln in lines)
        start, end = ws[0]["ts"], ws[-1]["te"] + 0.15
        plain = "\\N".join(" ".join(w["w"].upper() for w in ln) for ln in lines)
        # Ebene 0: weicher, unscharfer Schatten; Ebene 1: Schrift in Off-White
        events.append(f"Dialogue: 0,{ts(start)},{ts(end)},S,,0,0,0,,{{\\fad(180,120)\\blur16}}{plain}")
        events.append(f"Dialogue: 1,{ts(start)},{ts(end)},C,,0,0,0,,{{\\fad(180,120)}}{text}")
    # keine Überlappung: jeder Block endet spätestens, wenn der nächste beginnt
    for k in range(len(events) - 2):  # je Block 2 Ebenen → mit dem nächsten Block vergleichen
        cur_e, nxt = events[k].split(","), events[k + 2].split(",")
        if cur_e[2] > nxt[1]:
            cur_e[2] = nxt[1]
            events[k] = ",".join(cur_e)

    if headline:  # Schlagzeile oben, ganzer Clip, ruhig eingeblendet
        import textwrap
        rows = textwrap.wrap(headline.upper(), 20)
        htxt = "\\N".join(rows)
        events.append(f"Dialogue: 2,{ts(0)},{ts(total)},HS,,0,0,0,,{{\\fad(300,0)\\blur18}}{htxt}")
        events.append(f"Dialogue: 3,{ts(0)},{ts(total)},H,,0,0,0,,{{\\fad(300,0)}}{htxt}")

    margin_v = SAFE_BOTTOM + 120
    path.write_text("\n".join([
        "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 2", "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
        "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, "
        "Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        f"Style: C,{FONT_NAME},{FONT_SIZE},{OFFWHITE},{OFFWHITE},&H00000000,&H00000000,"
        f"0,0,0,0,100,100,{LETTER_SPACING},0,1,0,0,2,100,100,{margin_v},1",
        f"Style: S,{FONT_NAME},{FONT_SIZE},&H50000000,&H50000000,&H50000000,&H00000000,"
        f"0,0,0,0,100,100,{LETTER_SPACING},0,1,0,0,2,100,100,{margin_v},1",
        f"Style: H,{HEAD_FONT},{HEAD_SIZE},{OFFWHITE},{OFFWHITE},&H00000000,&H00000000,"
        f"0,0,0,0,100,100,{HEAD_SPACING},0,1,0,0,8,100,100,{SAFE_TOP + 40},1",
        f"Style: HS,{HEAD_FONT},{HEAD_SIZE},&H40000000,&H40000000,&H40000000,&H00000000,"
        f"0,0,0,0,100,100,{HEAD_SPACING},0,1,0,0,8,100,100,{SAFE_TOP + 40},1", "",
        "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
        *events]), encoding="utf-8")
    return len(events)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("spec", type=Path)
    p.add_argument("--stage", choices=["rough", "final"], required=True)
    a = p.parse_args()

    spec = json.loads(a.spec.read_text(encoding="utf-8"))
    base = a.spec.parent
    src = base / spec["source"]
    zooms = [x[2] if len(x) > 2 else 1.0 for x in spec["segments"]]
    segs = [[x[0], x[1]] for x in spec["segments"]]
    total = sum(e - s for s, e in segs)
    if total > 180:
        sys.exit(f"Clip wäre {total:.0f}s lang – über 3 Minuten schlägt Instagram ihn Nicht-Followern nicht vor.")
    music = spec.get("music")
    if music and not (base / music["file"]).exists():
        sys.exit(f"Musikdatei fehlt: {base / music['file']}")

    # Kopf-Nachführung: Zwischendatei (nur Ausschnitt verschoben), Zeiten darauf umrechnen
    rf = spec.get("reframe", {})
    inp, isegs, t0 = src, segs, 0.0
    if rf.get("mode") == "track":
        t0, t1 = min(x[0] for x in segs), max(x[1] for x in segs)
        inp = base / f"{a.spec.stem}_track.mp4"
        key = json.dumps([str(src), t0, t1, rf.get("zoom", 1.0), rf.get("smooth", 1.2)])
        keyf = inp.with_suffix(".key")
        if not inp.exists() or not keyf.exists() or keyf.read_text() != key:
            subprocess.run([sys.executable, str(Path(__file__).with_name("track_face.py")), str(src),
                            str(t0), str(t1), str(inp), "--zoom", str(rf.get("zoom", 1.0)),
                            "--smooth", str(rf.get("smooth", 1.2))], check=True)
            keyf.write_text(key)
        isegs = [[x[0] - t0, x[1] - t0] for x in segs]

    # Segmente schneiden und verbinden (kurze Audio-Blenden gegen Knackser an Schnittstellen)
    parts = []
    for i, (s, e) in enumerate(isegs):
        d = e - s
        z = zooms[i]
        punch = (f",crop=iw/{z}:ih/{z}:(iw-ow)/2:(ih-oh)*0.35,scale={W}:{H}" if z > 1.001 else "") + ",setsar=1"
        parts.append(f"[0:v]trim={s}:{e},setpts=PTS-STARTPTS,{reframe_filter(rf)}{punch}[v{i}];"
                     f"[0:a]atrim={s}:{e},asetpts=PTS-STARTPTS,"
                     f"afade=t=in:d=0.02,afade=t=out:st={max(0, d - 0.03)}:d=0.03[a{i}]")
    fc = ";".join(parts) + ";" + "".join(f"[v{i}][a{i}]" for i in range(len(segs))) + \
        f"concat=n={len(segs)}:v=1:a=1[vc][ac];[vc]fps={FPS}"

    stem = a.spec.stem
    if a.stage == "rough":
        out = base / f"{stem}_rohschnitt.mp4"
        fc += "[vo];[ac]anull[ao]"
        enc = ["-preset", "veryfast", "-crf", "23"]
    else:
        out = base / f"{stem}_final.mp4"
        fc += f",{GRADE}[graded];[1:v]format=rgba[grad];[graded][grad]overlay=0:0:format=auto:shortest=1"
        if spec.get("captions") or spec.get("headline"):
            words = json.loads((src.parent / "transcript.json").read_text(encoding="utf-8"))
            for k, v in (spec.get("corrections") or {}).items():  # geprüfte Korrekturen
                words[int(k)]["w"] = v
                words[int(k)]["filler"] = v == ""
            ass = base / f"{stem}.ass"
            n = build_ass(words, segs, spec.get("keywords"), ass, spec.get("headline", ""), total,
                          bool(spec.get("captions")),
                          ass_color(spec["keyword_color"]) if spec.get("keyword_color") else DARKRED)
            fc += f",ass='{ass}'"
            print(f"  {n} Untertitel-Blöcke")
        fc += "[vo];"
        if music:  # Stimme bleibt vorn: Musik leise, bei Sprache zusätzlich abgesenkt
            mi = 2
            fc += (f"[ac]aformat=channel_layouts=stereo,asplit[voice][sc];"
                   f"[{mi}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{total},"
                   f"volume={music.get('gain_db', -22)}dB[mus];"
                   f"[mus][sc]sidechaincompress=threshold=0.02:ratio=4:attack=30:release=600[duck];"
                   f"[voice][duck]amix=inputs=2:duration=first:normalize=0[ac2];[ac2]")
        else:
            fc += "[ac]"
        fc += "loudnorm=I=-14:TP=-1.5:LRA=11,aformat=channel_layouts=stereo[ao]"
        enc = ["-preset", "slow", "-crf", "18", "-profile:v", "high", "-maxrate", "12M", "-bufsize", "24M"]

    grad_in = ["-loop", "1", "-i", str(gradient_png(base / "verlauf.png"))] if a.stage == "final" else []
    if music and a.stage == "final":
        grad_in += ["-i", str(base / music["file"])]
    run(["ffmpeg", "-y", "-v", "error", "-i", str(inp), *grad_in, "-shortest", "-filter_complex", fc,
         "-map", "[vo]", "-map", "[ao]", "-c:v", "libx264", *enc, "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-movflags", "+faststart", str(out)])
    if a.stage == "final":  # 2. Durchgang: exakt auf −14 LUFS, Spitzen begrenzt (≈ −1,5 dBTP)
        import re
        m = subprocess.run(["ffmpeg", "-v", "info", "-i", str(out), "-af", "ebur128", "-f", "null", "-"],
                           capture_output=True, text=True).stderr
        lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", m)[-1])
        gain = -14.0 - lufs
        if abs(gain) > 0.3:
            tmp = out.with_suffix(".tmp.mp4")
            run(["ffmpeg", "-y", "-v", "error", "-i", str(out), "-c:v", "copy",
                 "-af", f"volume={gain:.2f}dB,alimiter=limit=0.84:level=false",
                 "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", str(tmp)])
            tmp.replace(out)
            print(f"  Lautheit {lufs:.1f} → −14 LUFS ({gain:+.1f} dB)")
    print(f"  → {out} ({total:.1f}s)")

    cover = spec.get("cover")
    if a.stage == "final" and cover:
        # sauberes Standbild aus der Quelle (Quellzeit), ohne Untertitel; Text = wörtliches Zitat
        import textwrap
        rows = textwrap.wrap(cover.get("text", "").upper(), 20)
        vf = (f"movie='{gradient_png(base / 'verlauf.png')}',format=rgba[grad];"
              f"[in]{reframe_filter(spec.get('reframe', {}))},{GRADE}[g0];[g0][grad]overlay=0:0")
        lh = 82
        y0 = SAFE_TOP + 40
        for j, row in enumerate(rows):
            row = row.replace("\\", "").replace("'", "\u2019").replace(":", "\\:").replace("%", "\\%")
            vf += (f",drawtext=font='{HEAD_FONT}':text='{row}':fontsize=64:fontcolor=0xF2EDE4:"
                   f"shadowcolor=black@0.5:shadowx=0:shadowy=3:x=(w-text_w)/2:y={y0 + j * lh}")
        # schärfstes Bild im Umkreis von ±0,7 s (vermeidet Bewegungsunschärfe beim Gehen)
        import cv2
        cap = cv2.VideoCapture(str(inp))
        fps_in = cap.get(cv2.CAP_PROP_FPS) or 30
        c0 = max(0.0, cover["time"] - t0 - 0.7)
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(c0 * fps_in))
        best_t, best_v = cover["time"] - t0, -1
        for k in range(int(1.4 * fps_in)):
            ok, fr = cap.read()
            if not ok:
                break
            v = cv2.Laplacian(cv2.cvtColor(cv2.resize(fr, (360, 640)), cv2.COLOR_BGR2GRAY), cv2.CV_64F).var()
            if v > best_v:
                best_v, best_t = v, c0 + k / fps_in
        print(f"  Titelbild: schärfstes Bild bei {best_t + t0:.2f}s (Quelle)")
        run(["ffmpeg", "-y", "-v", "error", "-ss", f"{best_t:.3f}", "-i", str(inp),
             "-frames:v", "1", "-vf", vf, "-q:v", "2", str(base / f"{stem}_titelbild.jpg")])
        print(f"  → {base / (stem + '_titelbild.jpg')}")


if __name__ == "__main__":
    main()
