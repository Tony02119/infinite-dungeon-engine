#!/bin/bash
# Day 18 sound: the Day 12 mixer (no ambience), then a gentle compressor + limiter (the raw mix peaked at -1 dB for -20.4 LUFS), then finalize at -14 LUFS.
set -e; cd "$(dirname "$0")/../.."
python3 -I tools/dungeon18/sound18.py episodes/dungeon18/episode.json out/dungeon18/mix.wav episodes/dungeon18
ffmpeg -v error -y -i out/dungeon18/mix.wav -af "acompressor=threshold=-20dB:ratio=3:attack=4:release=150:makeup=5dB,alimiter=limit=0.70:attack=2:release=80:level=false" -ar 48000 out/dungeon18/mix_lim.wav
python3 -I tools/dungeon12/finalize12.py out/dungeon18/video.mp4 out/dungeon18/mix_lim.wav out/dungeon18/infinite-dungeon-day18.mp4
