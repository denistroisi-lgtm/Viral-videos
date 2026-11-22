#!/bin/bash
# Cloud-Setup für Viral-videos (läuft vor Sessionstart, aus dem Ordner über dem Repo)
set -e
command -v ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg)
pip install -q faster-whisper numpy
if [ -d Viral-videos ]; then mkdir -p Viral-videos/raw Viral-videos/out; fi
pip install -q "opencv-python-headless<5"
