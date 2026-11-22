#!/usr/bin/env python3
"""Schritt 1: Transkript mit Zeitstempeln (Wortebene) – Grundlage für Clip-Vorschläge.

  python3 tools/transcribe.py work/<name>/source.mp4 [--lang de] [--model large-v3-turbo]

Schreibt neben die Arbeitskopie:
  transcript.json – alle Wörter mit Start/Ende (für Schnitt und Untertitel)
  transcript.md   – lesbar: Sätze mit [mm:ss.s], Pausen ≥ 0,7 s und Füllwörter markiert
Das Original wird nur gelesen, nie verändert.
"""
import argparse
import json
import re
import subprocess
from pathlib import Path

import numpy as np

# Nur eindeutige Füllwörter. Mehrdeutige Wörter („also“, „halt“, „ja“) werden NICHT markiert,
# weil sie Bedeutung tragen können – darüber entscheidest du.
FILLERS = {"äh", "ähm", "öh", "öhm", "hm", "hmm", "mhm", "äm", "eh", "ehm", "uh", "um", "uhm"}
PAUSE = 0.7


def norm(w):
    return re.sub(r"[^\wäöüß]", "", w.lower())


def fmt(t):
    return f"{int(t // 60):02d}:{t % 60:04.1f}"


def main():
    p = argparse.ArgumentParser()
    p.add_argument("video", type=Path)
    p.add_argument("--lang", default="de")
    p.add_argument("--model", default="large-v3-turbo")
    a = p.parse_args()

    from faster_whisper import WhisperModel
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(a.video), "-ac", "1", "-ar", "16000",
                          "-f", "s16le", "-"], check=True, capture_output=True).stdout
    audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768.0
    model = WhisperModel(a.model, device="cpu", compute_type="int8")
    # Füllwörter sollen erkannt werden, nicht weggeglättet: Prompt mit Füllwörtern
    segs, _ = model.transcribe(audio, language=a.lang, word_timestamps=True, vad_filter=False,
                               initial_prompt="Äh, ähm, also, ich meine, hm.")
    words = []
    for s in segs:
        for w in s.words or []:
            words.append({"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2),
                          "p": round(w.probability, 2), "filler": norm(w.word) in FILLERS})

    out = a.video.parent
    (out / "transcript.json").write_text(json.dumps(words, ensure_ascii=False, indent=1), encoding="utf-8")

    lines, cur, start = [], [], None
    for i, w in enumerate(words):
        if start is None:
            start = w["s"]
        if i and w["s"] - words[i - 1]["e"] >= PAUSE:
            cur.append(f"⟨Pause {w['s'] - words[i - 1]['e']:.1f}s⟩")
        tok = f"~~{w['w']}~~" if w["filler"] else (w["w"] + ("?" if w["p"] < 0.5 else ""))
        cur.append(tok)
        if w["w"].endswith((".", "?", "!")) or i == len(words) - 1:
            lines.append(f"[{fmt(start)}–{fmt(w['e'])}] " + " ".join(cur))
            cur, start = [], None
    head = (f"# Transkript: {a.video.name}\n\nModell: {a.model}, Sprache: {a.lang}. "
            f"~~durchgestrichen~~ = Füllwort, Wort? = unsicher erkannt, ⟨Pause⟩ ≥ {PAUSE}s.\n\n")
    (out / "transcript.md").write_text(head + "\n".join(lines) + "\n", encoding="utf-8")
    print(f"{len(words)} Wörter → {out / 'transcript.md'}")


if __name__ == "__main__":
    main()
