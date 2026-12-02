#!/usr/bin/env python3
"""Schnittliste für einen freigegebenen Abschnitt: leere Pausen raus, bedeutsame bleiben.

  python3 tools/plan_clip.py work/<name>/source.MOV <start> <ende> [--keep 0.35] [--last-pause 0.9]

Pausen werden am Ton erkannt (Stille ≥ 0,6 s), nicht an Wortgrenzen. Jede Pause wird auf
--keep Sekunden gekürzt; die letzte Pause vor dem Schlusssatz bleibt --last-pause lang
(Raum für den Gedanken). An Schnitten, die mehr als 0,8 s entfernen, wechselt der Bildausschnitt
dezent (Punch-in 1.0 ↔ 1.06), damit der Sprung ruhig wirkt statt zu ruckeln.
Ausgabe: JSON-Liste [[start, ende, zoom], …] für clip.json.
"""
import argparse
import json
import re
import subprocess


def silences(src, a, b, noise_db, min_d):
    """Stille über die mittlere Lautheit (RMS) in 50-ms-Fenstern – robust gegen Raumgeräusche."""
    import numpy as np
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-to", str(b), "-i", src,
                          "-ac", "1", "-ar", "8000", "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    n = len(x) // 400
    db = 20 * np.log10(np.sqrt((x[: n * 400].reshape(n, 400) ** 2).mean(axis=1)) + 1e-9)
    quiet = db < noise_db
    out, i = [], 0
    while i < n:
        if quiet[i]:
            j = i
            while j < n and quiet[j]:
                j += 1
            if (j - i) * 0.05 >= min_d:
                out.append((a + i * 0.05, a + j * 0.05))
            i = j
        else:
            i += 1
    return out


def noise_floor(src, a, b):
    """Stille-Schwelle: 26 dB unter der Sprechlautstärke (90. Perzentil)."""
    import numpy as np
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(a), "-to", str(b), "-i", src,
                          "-ac", "1", "-ar", "8000", "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    n = len(x) // 400
    rms = np.sqrt((x[: n * 400].reshape(n, 400) ** 2).mean(axis=1)) + 1e-9
    return float(20 * np.log10(np.percentile(rms, 90)) - 26)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("src")
    p.add_argument("start", type=float)
    p.add_argument("end", type=float)
    p.add_argument("--keep", type=float, default=0.35)
    p.add_argument("--last-pause", type=float, default=0.9)
    p.add_argument("--min", type=float, default=0.6)
    a = p.parse_args()

    thr = noise_floor(a.src, a.start, a.end)
    raw = silences(a.src, a.start, a.end, round(thr, 1), 0.25)
    merged = []  # Pausen zusammenfassen, die nur ein kurzes Geräusch (Atem, Rascheln) trennt
    for s, e in raw:
        if merged and s - merged[-1][1] < 0.35:
            merged[-1] = (merged[-1][0], e)
        else:
            merged.append((s, e))
    sil = [(s, e) for s, e in merged
           if e - s >= a.min and s > a.start + 0.05 and e < a.end - 0.05]
    segs, cur, zoom, notes = [], a.start, 1.0, []
    for i, (s, e) in enumerate(sil):
        keep = a.last_pause if i == len(sil) - 1 else a.keep
        if e - s <= keep:
            continue
        cut_from, cut_to = s + keep / 2, e - keep / 2
        segs.append([round(cur, 2), round(cut_from, 2), zoom])
        notes.append(f"Pause {s:.2f}–{e:.2f} ({e - s:.1f}s) → {keep:.2f}s")
        if cut_to - cut_from > 0.8:
            zoom = 1.06 if zoom == 1.0 else 1.0
        cur = cut_to
    segs.append([round(cur, 2), round(a.end, 2), zoom])
    total = sum(e - s for s, e, _ in segs)
    print(json.dumps({"segments": segs, "notes": notes, "threshold_db": round(thr, 1),
                      "length": round(total, 2)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
