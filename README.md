# Viral-videos

Rohmaterial → Instagram-Reels (1080×1920, 30 fps, H.264/AAC, −14 LUFS).

```bash
# Rohclips aus per Link freigegebenem Drive laden (Datei-IDs):
python3 tools/fetch_drive.py raw/ <file_id> <file_id> ...
# Rohclips nach raw/ legen (nicht im Git), dann:
python3 tools/make_reels.py raw/ out/ --length 20 --hook "Warte bis zum Ende" --watermark "@deinaccount" --captions
```

Optionen: `--crop` (Center-Crop statt Blur-Hintergrund), `--lang de`, `--hook-secs 2.5`, `--preset medium`.
Pro Clip entstehen `out/<name>_reel.mp4` und ein Cover `out/<name>_reel.jpg`.

Cloud-Umgebung: `setup.sh` installiert ffmpeg + faster-whisper. Netzwerk: huggingface.co (Whisper-Modell),
drive.usercontent.google.com (Rohvideos per Drive-Freigabelink).
