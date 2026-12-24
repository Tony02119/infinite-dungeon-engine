#!/bin/bash
# Day 20 sound: the Day 12 mixer (no ambience), then a gentle compressor + limiter (the raw mix peaked at -1 dB for -20.4 LUFS), then finalize at -14 LUFS.
set -e; cd "$(dirname "$0")/../.."
python3 -I tools/dungeon20/sound20.py episodes/dungeon20/episode.json out/dungeon20/mix.wav episodes/dungeon20
ffmpeg -v error -y -i out/dungeon20/mix.wav -af "acompressor=threshold=-20dB:ratio=3:attack=4:release=150:makeup=5dB,alimiter=limit=0.70:attack=2:release=80:level=false" -ar 48000 out/dungeon20/mix_lim.wav
python3 -I tools/dungeon12/finalize12.py out/dungeon20/video.mp4 out/dungeon20/mix_lim.wav out/dungeon20/infinite-dungeon-day20.mp4
