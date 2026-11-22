# Viral-videos – Reel-Schnitt für Denis Troisi

Ablauf (jede Stufe erst nach Freigabe):

1. **Rohmaterial holen** – nur Kopien, Originale bleiben unberührt:
   `python3 tools/fetch_drive.py work/<name>/ <drive_file_id>` (Datei per Link freigegeben)
2. **Transkript**: `python3 tools/transcribe.py work/<name>/<datei>` → `transcript.md` + `transcript.json`
3. **Clip-Vorschläge** als Tabelle (Start/Ende, erster/letzter Satz, Länge, Kernaussage, Leitlinie, Kontextrisiko) → Freigabe
4. **Rohschnitt**: `clip.json` anlegen, `python3 tools/render.py work/<name>/clip01.json --stage rough` → Freigabe
5. **Final** (Untertitel, Farbe, Ton, Titelbild): `... --stage final`

Kopf-Nachführung: in clip.json `"reframe": {"mode": "track", "zoom": 1.0, "smooth": 1.2}` – verschiebt nur den Ausschnitt (YuNet-Gesichtserkennung, stark geglättet), keine Retusche.

Technik: 1080×1920, 30 fps, H.264 + AAC Stereo, −14 LUFS, max. 3 Minuten.
Untertitel: wörtlich, max. 2 Zeilen, Off-White (#F2EDE4) mit dezentem Schatten, ruhiges Ein-/Ausblenden,
max. ein Schlüsselwort pro Satz in tiefem Rot, unten ≥ 350 px Safe Zone.
Look: natürlich, warm, Sättigung leicht reduziert. Kein Hook-Text, kein CTA, keine Musik ohne Freigabe.

Arbeitsordner `work/`, `raw/`, `out/` sind nicht im Git.
