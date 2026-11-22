#!/usr/bin/env python3
"""Rohmaterial -> Instagram-Reels (1080x1920, 30 fps, H.264/AAC, -14 LUFS).

Pro Rohclip:
  1. findet den stärksten Abschnitt (Audio-Energie + Schnittdichte),
  2. formatiert auf 9:16 (scharfes Bild mittig, unscharfer Hintergrund – oder Center-Crop),
  3. blendet in den ersten Sekunden einen Hook-Text ein,
  4. brennt optional Wort-für-Wort-Untertitel ein (faster-whisper, falls installiert + Modell erreichbar),
  5. normalisiert die Lautheit und schreibt Reel + Cover-Bild.

Beispiel:
  python3 tools/make_reels.py raw/ out/ --length 20 --hook "Warte bis zum Ende 😳"
  python3 tools/make_reels.py raw/clip.mp4 out/ --crop --captions --lang de
"""
import argparse
import json
import subprocess
import sys
from pathlib import Path

import numpy as np

W, H, FPS = 1080, 1920, 30
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
VIDEO_EXT = {".mp4", ".mov", ".m4v", ".mkv", ".avi", ".mts"}


def run(cmd, **kw):
    return subprocess.run(cmd, check=True, capture_output=True, **kw)


def probe(path):
    out = run(["ffprobe", "-v", "error", "-print_format", "json",
               "-show_format", "-show_streams", str(path)]).stdout
    info = json.loads(out)
    has_audio = any(s["codec_type"] == "audio" for s in info["streams"])
    return float(info["format"]["duration"]), has_audio


def audio_energy(path, sr=8000):
    """RMS-Lautheit pro Sekunde."""
    raw = run(["ffmpeg", "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(sr),
               "-f", "s16le", "-"]).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32)
    n = len(a) // sr
    if n == 0:
        return np.zeros(1)
    return np.sqrt((a[: n * sr].reshape(n, sr) ** 2).mean(axis=1))


def scene_changes(path, dur):
    """Anzahl Szenenwechsel pro Sekunde (Schnitte/Bewegung = Dynamik)."""
    res = subprocess.run(
        ["ffmpeg", "-v", "info", "-i", str(path), "-vf",
         "scale=160:-2,select='gt(scene,0.25)',showinfo", "-an", "-f", "null", "-"],
        capture_output=True, text=True)
    hist = np.zeros(max(1, int(dur) + 1))
    for line in res.stderr.splitlines():
        if "pts_time:" in line:
            t = float(line.split("pts_time:")[1].split()[0])
            hist[min(int(t), len(hist) - 1)] += 1
    return hist


def best_window(path, dur, has_audio, length):
    if dur <= length:
        return 0.0, dur
    n = int(dur)
    score = np.zeros(n)
    if has_audio:
        e = audio_energy(path)[:n]
        if e.max() > 0:
            score[: len(e)] += e / e.max()
    s = scene_changes(path, dur)[:n]
    if s.max() > 0:
        score[: len(s)] += 0.7 * s / s.max()
    L = int(length)
    sums = np.convolve(score, np.ones(L), "valid")
    # Hook zählt doppelt: die ersten 3 s des Fensters sollen stark sein
    hook = np.convolve(score, np.ones(3), "valid")[: len(sums)]
    start = int(np.argmax(sums + hook))
    return float(start), float(L)


def esc(text):
    return text.replace("\\", "\\\\").replace(":", "\\:").replace("'", "’").replace("%", "\\%")


def transcribe_ass(path, start, length, lang, ass_path):
    """Wort-für-Wort-Untertitel als ASS. Gibt False zurück, wenn Whisper nicht verfügbar ist."""
    try:
        from faster_whisper import WhisperModel
        model = WhisperModel("small", device="cpu", compute_type="int8")
    except Exception as e:  # Paket fehlt oder Modell-Download blockiert
        print(f"  ! Untertitel übersprungen: {e.__class__.__name__}: {str(e)[:120]}", file=sys.stderr)
        return False
    # Audio selbst per ffmpeg dekodieren (unabhängig von PyAV-Versionen)
    pcm = run(["ffmpeg", "-v", "error", "-ss", str(start), "-t", str(length), "-i", str(path),
               "-ac", "1", "-ar", "16000", "-f", "s16le", "-"]).stdout
    audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768.0
    try:
        segs, _ = model.transcribe(audio, language=lang, word_timestamps=True, vad_filter=True)
        words = [w for s in segs for w in (s.words or [])]
    except Exception as e:
        print(f"  ! Untertitel fehlgeschlagen: {e.__class__.__name__}: {str(e)[:120]}", file=sys.stderr)
        return False

    def ts(t):
        return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"

    lines = [
        "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, "
        "Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, "
        "Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        "Style: W,DejaVu Sans,96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H80000000,"
        "-1,0,0,0,100,100,0,0,1,7,3,2,60,60,560,1", "",
        "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
    ]
    # 2-3 Wörter pro Einblendung, aktuelles Wort gelb
    chunk = []
    for i, w in enumerate(words):
        chunk.append(w)
        if len(chunk) == 3 or i == len(words) - 1 or w.word.strip().endswith((".", "?", "!", ",")):
            for j, cur in enumerate(chunk):
                txt = " ".join(
                    ("{\\c&H00F0FF&\\fscx110\\fscy110}" if k == j else "{\\c&HFFFFFF&\\fscx100\\fscy100}")
                    + c.word.strip().upper() for k, c in enumerate(chunk))
                end = chunk[j + 1].start if j + 1 < len(chunk) else cur.end
                lines.append(f"Dialogue: 0,{ts(cur.start)},{ts(end)},W,,0,0,0,,{txt}")
            chunk = []
    ass_path.write_text("\n".join(lines), encoding="utf-8")
    return bool(words)


def make_reel(src, out_dir, a):
    dur, has_audio = probe(src)
    start, length = best_window(src, dur, has_audio, a.length)
    stem = src.stem.replace(" ", "_")
    out = out_dir / f"{stem}_reel.mp4"
    print(f"• {src.name}: {dur:.1f}s → Ausschnitt {start:.1f}–{start + length:.1f}s")

    if a.crop:
        v = f"[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1[base]"
    else:
        v = (f"[0:v]split[bg][fg];"
             f"[bg]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},boxblur=30:5,eq=brightness=-0.15[bgb];"
             f"[fg]scale={W}:{H}:force_original_aspect_ratio=decrease,setsar=1[fgs];"
             f"[bgb][fgs]overlay=(W-w)/2:(H-h)/2[base]")
    # leichter Punch-in für Dynamik + Farbe etwas kräftiger
    v += f";[base]eq=saturation=1.15:contrast=1.05,fps={FPS}[v0]"
    last = "v0"
    if a.hook:
        v += (f";[{last}]drawtext=fontfile={FONT}:text='{esc(a.hook)}':fontsize=78:fontcolor=white:"
              f"borderw=8:bordercolor=black:x=(w-text_w)/2:y=h*0.16:enable='lt(t,{a.hook_secs})'[v1]")
        last = "v1"
    ass = out_dir / f"{stem}.ass"
    if a.captions and has_audio and transcribe_ass(src, start, length, a.lang, ass):
        v += f";[{last}]ass='{ass}'[v2]"
        last = "v2"
    if a.watermark:
        v += (f";[{last}]drawtext=fontfile={FONT}:text='{esc(a.watermark)}':fontsize=40:"
              f"fontcolor=white@0.7:x=(w-text_w)/2:y=h*0.90[v3]")
        last = "v3"

    cmd = ["ffmpeg", "-y", "-v", "error", "-ss", str(start), "-t", str(length), "-i", str(src)]
    if not has_audio:
        cmd += ["-f", "lavfi", "-t", str(length), "-i", "anullsrc=r=48000:cl=stereo"]
    cmd += ["-filter_complex", v, "-map", f"[{last}]"]
    if has_audio:
        cmd += ["-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-map", "0:a:0"]
    else:
        cmd += ["-map", "1:a"]
    cmd += ["-c:v", "libx264", "-preset", a.preset, "-crf", "19", "-profile:v", "high",
            "-pix_fmt", "yuv420p", "-maxrate", "12M", "-bufsize", "24M",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", str(out)]
    run(cmd)
    run(["ffmpeg", "-y", "-v", "error", "-ss", str(min(1.0, length / 2)), "-i", str(out),
         "-frames:v", "1", "-q:v", "2", str(out.with_suffix(".jpg"))])
    ass.unlink(missing_ok=True)
    print(f"  → {out}")
    return out


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("input", type=Path, help="Videodatei oder Ordner mit Rohmaterial")
    p.add_argument("output", type=Path, help="Zielordner")
    p.add_argument("--length", type=float, default=20, help="Reel-Länge in Sekunden (Standard 20)")
    p.add_argument("--hook", default="", help="Hook-Text, der am Anfang eingeblendet wird")
    p.add_argument("--hook-secs", type=float, default=2.5)
    p.add_argument("--captions", action="store_true", help="Auto-Untertitel (faster-whisper)")
    p.add_argument("--lang", default="de")
    p.add_argument("--crop", action="store_true", help="Center-Crop statt Blur-Hintergrund")
    p.add_argument("--watermark", default="", help="z. B. @deinaccount")
    p.add_argument("--preset", default="medium")
    a = p.parse_args()

    files = ([a.input] if a.input.is_file()
             else sorted(f for f in a.input.rglob("*") if f.suffix.lower() in VIDEO_EXT))
    if not files:
        sys.exit(f"Keine Videos in {a.input} gefunden.")
    a.output.mkdir(parents=True, exist_ok=True)
    for f in files:
        try:
            make_reel(f, a.output, a)
        except subprocess.CalledProcessError as e:
            print(f"  ! Fehler bei {f.name}: {e.stderr.decode()[-400:]}", file=sys.stderr)


if __name__ == "__main__":
    main()
