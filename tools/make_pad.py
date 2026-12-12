#!/usr/bin/env python3
"""Eigene, lizenzfreie Klangfläche (Pad) als dezente Musik unter der Stimme.

  python3 tools/make_pad.py work/<name>/pad.wav <dauer> [--swell 20.8 28.0] [--chords Am,F,C,G]

Selbst erzeugt (Sinus-Teiltöne, leicht verstimmt, weich gefiltert) – keine fremde Musik,
kein Urheberrecht Dritter, kein Konflikt mit Instagrams Originalitätsregeln.
--swell A B: ab Sekunde A wird die Fläche bis Sekunde B langsam voller (Betonung des Kerngedankens),
danach bleibt sie, am Ende 2,5 s Ausblenden.
"""
import argparse
import wave

import numpy as np

SR = 48000
NOTES = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def chord_freqs(name):
    minor = name.endswith("m")
    root = NOTES[name[0]]
    third = 3 if minor else 4
    base = 110.0 * 2 ** ((root - 9) / 12)  # um A2 herum
    if base < 98:
        base *= 2
    semis = [0, 7, 12, 12 + third, 19, 24 + 2]  # Grundton, Quinte, Oktave, Terz, Quinte, None (9)
    return [base * 2 ** (s / 12) for s in semis]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("out")
    p.add_argument("duration", type=float)
    p.add_argument("--swell", type=float, nargs=2, default=None)
    p.add_argument("--chords", default="Am,F,C,G")
    a = p.parse_args()

    n = int(a.duration * SR)
    t = np.arange(n) / SR
    chords = a.chords.split(",")
    seg = a.duration / len(chords)
    xf = min(2.5, seg / 2)
    out = np.zeros((n, 2))
    rng = np.random.default_rng(7)
    for i, ch in enumerate(chords):
        s0, s1 = i * seg - (xf if i else 0), (i + 1) * seg + (xf if i < len(chords) - 1 else 0)
        env = np.clip(np.minimum((t - s0) / xf, (s1 - t) / xf), 0, 1)
        env = env * env * (3 - 2 * env)
        if not env.any():
            continue
        for k, f in enumerate(chord_freqs(ch)):
            amp = 0.22 / (1 + 0.6 * k)
            for side, det in ((0, -0.15), (1, 0.15)):  # leichte Verstimmung → Breite
                ph = rng.uniform(0, 2 * np.pi)
                lfo = 1 + 0.12 * np.sin(2 * np.pi * (0.07 + 0.02 * k) * t + ph)
                out[:, side] += amp * env * lfo * np.sin(2 * np.pi * (f + det) * t + ph)

    # weich: Tiefpass im Frequenzbereich (sanfte Flanke ab ~1,6 kHz)
    f = np.fft.rfftfreq(n, 1 / SR)
    lp = 1 / (1 + (f / 1600) ** 4)
    for c in range(2):
        out[:, c] = np.fft.irfft(np.fft.rfft(out[:, c]) * lp, n)

    # Lautstärke-Verlauf: leise Basis, Anschwellen zum Kerngedanken, Ein-/Ausblenden
    vol = np.full(n, 0.55)
    if a.swell:
        sa, sb = a.swell
        r = np.clip((t - sa) / max(0.1, sb - sa), 0, 1)
        vol = 0.55 + 0.45 * r * r * (3 - 2 * r)
    vol *= np.clip(t / 2.0, 0, 1) * np.clip((a.duration - t) / 2.5, 0, 1)
    out *= vol[:, None]
    out /= np.abs(out).max() + 1e-9
    out *= 0.7
    pcm = (out * 32767).astype(np.int16)
    with wave.open(a.out, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f"  ✓ {a.out} ({a.duration:.1f}s, Akkorde {a.chords})")


if __name__ == "__main__":
    main()
