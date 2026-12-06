#!/usr/bin/env python3
"""Ruhige Kopf-Nachführung: legt den 9:16-Ausschnitt so, dass der Kopf mittig bleibt.

Nur der Bildausschnitt bewegt sich – keine Retusche, keine Veränderung des Aussehens.
Die Bahn wird stark geglättet (kein Zucken, kein Zoom-Gewitter); der Zoom ist konstant.

  python3 tools/track_face.py <quelle> <start> <ende> <ausgabe.mp4> [--zoom 1.0] [--smooth 1.2]

Wird von render.py für reframe.mode = "track" aufgerufen.
"""
import argparse
import os
import subprocess

import cv2
import numpy as np

W, H = 1080, 1920
DETECT_FPS = 6          # Gesichtserkennung ~6×/s reicht, dazwischen wird interpoliert
FACE_Y = 0.42           # Kopfmitte etwas über Bildmitte (Untertitel-Bereich bleibt frei)


def yunet():
    """YuNet (OpenCV, frei) – erkennt auch nahe, geneigte Gesichter zuverlässig."""
    try:
        from huggingface_hub import hf_hub_download
        path = hf_hub_download("opencv/face_detection_yunet", "face_detection_yunet_2023mar.onnx")
        return cv2.FaceDetectorYN.create(path, "", (320, 320), 0.6, 0.3, 50)
    except Exception as e:
        print(f"  ! YuNet nicht verfügbar ({e.__class__.__name__}) – nehme Haar-Detektor")
        return None


def detect_path(cap, fps, f0, f1):
    det = yunet()
    casc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    step = max(1, round(fps / DETECT_FPS))
    xs, ys, ts, sizes = [], [], [], []
    cap.set(cv2.CAP_PROP_POS_FRAMES, f0)
    for i in range(f0, f1):
        if not cap.grab():
            break
        if (i - f0) % step:
            continue
        ok, frame = cap.retrieve()
        if not ok:
            continue
        h, w = frame.shape[:2]
        s = 480 / max(h, w)
        small = cv2.resize(frame, None, fx=s, fy=s)
        if det is not None:
            det.setInputSize((small.shape[1], small.shape[0]))
            _, faces = det.detect(small)
            faces = [] if faces is None else [f[:4] for f in faces]
        else:
            faces = casc.detectMultiScale(cv2.cvtColor(small, cv2.COLOR_BGR2GRAY), 1.1, 6, minSize=(60, 60))
        if len(faces):
            x, y, fw, fh = max(faces, key=lambda f: f[2] * f[3])  # größtes Gesicht = du
            xs.append((x + fw / 2) / s / w)
            ys.append((y + fh / 2) / s / h)
            sizes.append(fh / s / h)
            ts.append(i)
    xs, ys = np.array(xs), np.array(ys)
    # Ausreißer (Fehlerkennungen) entfernen: Abweichung vom gleitenden Median
    if len(xs) > 5:
        def med(v):
            return np.array([np.median(v[max(0, k - 3):k + 4]) for k in range(len(v))])
        keep = (np.abs(xs - med(xs)) < 0.08) & (np.abs(ys - med(ys)) < 0.08)
        xs, ys, ts, sizes = xs[keep], ys[keep], np.array(ts)[keep], np.array(sizes)[keep]
    return np.array(ts), xs, ys, np.array(sizes)


def smooth(v, sigma_frames):
    if sigma_frames < 1:
        return v
    r = int(3 * sigma_frames)
    k = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma_frames) ** 2)
    k /= k.sum()
    pad = np.pad(v, r, mode="edge")
    return np.convolve(pad, k, mode="valid")


def main():
    p = argparse.ArgumentParser()
    p.add_argument("src")
    p.add_argument("start", type=float)
    p.add_argument("end", type=float)
    p.add_argument("out")
    p.add_argument("--zoom", type=float, default=1.0, help="1.0 = größtmöglicher 9:16-Ausschnitt")
    p.add_argument("--smooth", type=float, default=1.2, help="Glättung in Sekunden (größer = ruhiger)")
    a = p.parse_args()

    # iPhone nimmt bei wenig Licht mit variabler Bildrate auf (ausgelassene Bilder). OpenCV zählt
    # nur Bilder, nicht Zeitstempel → Bild läuft dem Ton davon. Deshalb zuerst zeitgenau auf
    # konstante 30 fps bringen (Arbeitskopie, nahezu verlustfrei), dann ab 0 weiterarbeiten.
    cfr = a.out + ".cfr.mov"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(a.start), "-to", str(a.end), "-i", a.src,
                    "-map", "0:v:0", "-map", "0:a:0", "-vf", "fps=30", "-c:v", "libx264", "-preset",
                    "ultrafast", "-crf", "14", "-c:a", "copy", cfr], check=True)
    a.src, a.end, a.start = cfr, a.end - a.start, 0.0
    cap = cv2.VideoCapture(a.src)
    fps = 30.0
    sw, sh = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)), int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    f0, f1 = int(round(a.start * fps)), int(round(a.end * fps))
    n = f1 - f0

    # größter 9:16-Ausschnitt, der ins Quellbild passt, geteilt durch Zoom
    ch = min(sh, sw * 16 / 9) / a.zoom
    cw = ch * 9 / 16
    ts, xs, ys, sizes = detect_path(cap, fps, f0, f1)
    frames = np.arange(f0, f1)
    if len(ts) < 2:
        print("  ! kaum Gesicht erkannt – Ausschnitt bleibt mittig")
        cx = np.full(n, sw / 2)
        cy = np.full(n, sh / 2)
    else:
        cx = np.interp(frames, ts, xs) * sw
        cy = np.interp(frames, ts, ys) * sh
        cx, cy = smooth(cx, a.smooth * fps), smooth(cy, a.smooth * fps)
        print(f"  Gesicht in {len(ts)} von {int(n / max(1, round(fps / DETECT_FPS)))} Proben erkannt")
    # Ausschnitt so legen, dass der Kopf bei (0.5, FACE_Y) sitzt – innerhalb der Bildgrenzen
    x0 = np.clip(cx - cw / 2, 0, sw - cw)
    y0 = np.clip(cy - ch * FACE_Y, 0, sh - ch)
    room_x, room_y = sw - cw, sh - ch
    print(f"  Quelle {sw}×{sh}, Ausschnitt {cw:.0f}×{ch:.0f}, Spielraum {room_x:.0f}×{room_y:.0f} px")

    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
         "-r", str(fps), "-i", "-", "-ss", str(a.start), "-t", str(a.end - a.start), "-i", a.src,
         "-map", "0:v", "-map", "1:a:0", "-c:v", "libx264", "-preset", "medium", "-crf", "14",
         "-pix_fmt", "yuv420p", "-c:a", "copy", "-shortest", a.out], stdin=subprocess.PIPE)
    cap.set(cv2.CAP_PROP_POS_FRAMES, f0)
    for i in range(n):
        ok, frame = cap.read()
        if not ok:
            break
        # Subpixel-genauer Ausschnitt (verhindert Treppchen-Ruckeln bei langsamer Bewegung)
        M = np.float32([[W / cw, 0, -x0[i] * W / cw], [0, H / ch, -y0[i] * H / ch]])
        enc.stdin.write(cv2.warpAffine(frame, M, (W, H), flags=cv2.INTER_CUBIC,
                                       borderMode=cv2.BORDER_REPLICATE).tobytes())
    enc.stdin.close()
    enc.wait()
    os.remove(cfr)
    print(f"  → {a.out}")


if __name__ == "__main__":
    main()
