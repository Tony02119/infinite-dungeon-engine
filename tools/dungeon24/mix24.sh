#!/bin/bash
# Day 24 sound: the Day 12 mixer (no ambience, the CC0 SFX Kit), then a gentle compressor + limiter, then finalize at -14 LUFS.
set -e; cd "$(dirname "$0")/../.."
python3 -I tools/dungeon24/sound24.py episodes/dungeon24/episode.json out/dungeon24/mix.wav episodes/dungeon24
ffmpeg -v error -y -i out/dungeon24/mix.wav -af "acompressor=threshold=-20dB:ratio=3:attack=4:release=150:makeup=5dB,alimiter=limit=0.70:attack=2:release=80:level=false" -ar 48000 out/dungeon24/mix_lim.wav
python3 -I tools/dungeon12/finalize12.py out/dungeon24/video.mp4 out/dungeon24/mix_lim.wav out/dungeon24/infinite-dungeon-day24.mp4
